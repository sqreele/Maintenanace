from sqladmin import ModelView
from app.models.user import User, UserProfile
from app.models.property import Property, Room
from app.models.maintenance import Topic, Job, PreventiveMaintenance
from app.models.machine import Machine

class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.email, User.is_active, User.created_at]
    column_searchable_list = [User.email]
    column_sortable_list = [User.id, User.email, User.created_at]
    can_create = True
    can_edit = True
    can_delete = True

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.user_id, UserProfile.first_name, UserProfile.last_name]
    column_searchable_list = [UserProfile.first_name, UserProfile.last_name]
    can_create = True
    can_edit = True
    can_delete = True

class PropertyAdmin(ModelView, model=Property):
    column_list = [Property.id, Property.name, Property.address, Property.created_at]
    column_searchable_list = [Property.name, Property.address]
    can_create = True
    can_edit = True
    can_delete = True

class RoomAdmin(ModelView, model=Room):
    column_list = [Room.room_id, Room.name, Room.property_id, Room.created_at]
    column_searchable_list = [Room.name]
    can_create = True
    can_edit = True
    can_delete = True

class TopicAdmin(ModelView, model=Topic):
    column_list = [Topic.id, Topic.name, Topic.description, Topic.created_at]
    column_searchable_list = [Topic.name, Topic.description]
    can_create = True
    can_edit = True
    can_delete = True

class JobAdmin(ModelView, model=Job):
    column_list = [Job.id, Job.job_id, Job.status, Job.priority, Job.created_at]
    column_searchable_list = [Job.job_id, Job.description]
    can_create = True
    can_edit = True
    can_delete = True

class PreventiveMaintenanceAdmin(ModelView, model=PreventiveMaintenance):
    column_list = [PreventiveMaintenance.id, PreventiveMaintenance.pm_id, PreventiveMaintenance.pmtitle, PreventiveMaintenance.frequency, PreventiveMaintenance.scheduled_date]
    column_searchable_list = [PreventiveMaintenance.pm_id, PreventiveMaintenance.pmtitle]
    can_create = True
    can_edit = True
    can_delete = True

class MachineAdmin(ModelView, model=Machine):
    column_list = [Machine.id, Machine.name, Machine.model, Machine.room_id, Machine.created_at]
    column_searchable_list = [Machine.name, Machine.model, Machine.serial_number]
    can_create = True
    can_edit = True
    can_delete = True