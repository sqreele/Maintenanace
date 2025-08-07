from sqlalchemy import Column, String, Integer, Boolean, DateTime, Text, ForeignKey, Table, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum
import secrets
import string
from datetime import datetime

# Association tables
job_room_association = Table(
    'job_room',
    Base.metadata,
    Column('job_id', Integer, ForeignKey('jobs.id')),
    Column('room_id', Integer, ForeignKey('rooms.room_id'))
)

job_topic_association = Table(
    'job_topic',
    Base.metadata,
    Column('job_id', Integer, ForeignKey('jobs.id')),
    Column('topic_id', Integer, ForeignKey('topics.id'))
)

job_image_association = Table(
    'job_image_assoc',
    Base.metadata,
    Column('job_id', Integer, ForeignKey('jobs.id')),
    Column('image_id', Integer, ForeignKey('job_images.id'))
)

pm_topic_association = Table(
    'pm_topic',
    Base.metadata,
    Column('pm_id', Integer, ForeignKey('preventive_maintenances.id')),
    Column('topic_id', Integer, ForeignKey('topics.id'))
)

class FrequencyEnum(str, enum.Enum):
    daily = "daily"
    weekly = "weekly"
    monthly = "monthly"
    quarterly = "quarterly"
    semi_annual = "semi_annual"
    annual = "annual"
    custom = "custom"

class StatusEnum(str, enum.Enum):
    pending = "pending"
    in_progress = "in_progress"
    waiting_sparepart = "waiting_sparepart"
    completed = "completed"
    cancelled = "cancelled"

class PriorityEnum(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"

class PreventiveMaintenance(Base):
    __tablename__ = "preventive_maintenances"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=True)
    pmtitle = Column(Text, default="No title")
    pm_id = Column(String(16), unique=True, index=True)
    scheduled_date = Column(DateTime(timezone=True))
    completed_date = Column(DateTime(timezone=True), nullable=True)
    frequency = Column(Enum(FrequencyEnum), default=FrequencyEnum.monthly)
    custom_days = Column(Integer, nullable=True)
    next_due_date = Column(DateTime(timezone=True), nullable=True, index=True)
    before_image = Column(String(255), nullable=True)
    after_image = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    created_by_id = Column(Integer, ForeignKey("users.id"))
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    job = relationship("Job", back_populates="preventive_maintenance")
    created_by = relationship("User", back_populates="created_preventive_maintenances")
    topics = relationship("Topic", secondary=pm_topic_association, back_populates="preventive_maintenances")
    machines = relationship("Machine", secondary="machine_pm", back_populates="preventive_maintenances")
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.pm_id:
            timestamp = datetime.now().strftime('%y')
            unique_id = ''.join(secrets.choice(string.hexdigits.upper()) for _ in range(6))
            self.pm_id = f"pm{timestamp}{unique_id}"

class Job(Base):
    __tablename__ = "jobs"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(String(16), unique=True, index=True)
    is_preventivemaintenance = Column(Boolean, default=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    updated_by_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    is_defective = Column(Boolean, default=False)
    description = Column(Text)
    remarks = Column(Text)
    status = Column(Enum(StatusEnum), default=StatusEnum.pending, index=True)
    priority = Column(Enum(PriorityEnum), default=PriorityEnum.medium)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="maintenance_jobs", foreign_keys=[user_id])
    updated_by = relationship("User", back_populates="updated_jobs", foreign_keys=[updated_by_id])
    rooms = relationship("Room", secondary=job_room_association, back_populates="jobs")
    topics = relationship("Topic", secondary=job_topic_association, back_populates="jobs")
    images = relationship("JobImage", secondary=job_image_association, back_populates="jobs")
    job_images = relationship("JobImage", back_populates="job", cascade="all, delete-orphan")
    preventive_maintenance = relationship("PreventiveMaintenance", back_populates="job", uselist=False)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.job_id:
            timestamp = datetime.now().strftime('%y')
            unique_id = ''.join(secrets.choice(string.hexdigits.upper()) for _ in range(6))
            self.job_id = f"j{timestamp}{unique_id}"

class JobImage(Base):
    __tablename__ = "job_images"
    
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    image = Column(String(255), nullable=True)
    uploaded_by_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    job = relationship("Job", back_populates="job_images")
    jobs = relationship("Job", secondary=job_image_association, back_populates="images")
    uploaded_by = relationship("User", back_populates="uploaded_job_images")

class Topic(Base):
    __tablename__ = "topics"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    jobs = relationship("Job", secondary=job_topic_association, back_populates="topics")
    preventive_maintenances = relationship("PreventiveMaintenance", secondary=pm_topic_association, back_populates="topics")