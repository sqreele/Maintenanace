from sqlalchemy import Column, String, Integer, Boolean, DateTime, Text, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

# Association table for machine and preventive maintenance
machine_pm = Table(
    'machine_pm',
    Base.metadata,
    Column('machine_id', Integer, ForeignKey('machines.id')),
    Column('pm_id', Integer, ForeignKey('preventive_maintenances.id'))
)

class Machine(Base):
    __tablename__ = "machines"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    model = Column(String(255))
    serial_number = Column(String(255))
    manufacturer = Column(String(255))
    description = Column(Text)
    status = Column(String(50), default="active")
    property_id = Column(Integer, ForeignKey("properties.id"))
    room_id = Column(Integer, ForeignKey("rooms.room_id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    property = relationship("Property", back_populates="machines")
    room = relationship("Room", back_populates="machines")
    preventive_maintenances = relationship("PreventiveMaintenance", secondary=machine_pm, back_populates="machines")