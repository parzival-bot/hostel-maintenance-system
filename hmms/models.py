from datetime import datetime
from hmms import db, login_manager
from flask_login import UserMixin

# This function is required by Flask-Login to load a user from the database
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), nullable=False) # 'student', 'warden', 'technician'
    
    # Student-specific fields
    room_number = db.Column(db.String(20), nullable=True)
    hostel_block = db.Column(db.String(20), nullable=True)
    
    # Technician-specific fields
    skill_specialty = db.Column(db.String(50), nullable=True) # e.g., 'Plumbing', 'Electrical'
    availability = db.Column(db.String(20), nullable=True, default='Available') # 'Available', 'Unavailable'
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    # For a student: complaints they have filed
    complaints_filed = db.relationship('Complaint', foreign_keys='Complaint.student_id', back_populates='student', lazy=True)
    # For a warden: complaints they are managing
    complaints_managed = db.relationship('Complaint', foreign_keys='Complaint.warden_id', back_populates='warden', lazy=True)
    # For a technician: complaints assigned to them
    complaints_assigned = db.relationship('Complaint', foreign_keys='Complaint.technician_id', back_populates='technician', lazy=True)

    def __repr__(self):
        return f"User('{self.name}', '{self.email}', '{self.role}')"

class Complaint(db.Model):
    __tablename__ = 'complaints'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    technician_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    warden_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    
    issue_type = db.Column(db.String(50), nullable=False) # e.g., 'Electrical', 'Plumbing', 'Carpentry'
    description = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(20), nullable=False) # 'Low', 'Medium', 'High'
    status = db.Column(db.String(20), nullable=False, default='New') # 'New', 'Assigned', 'In Progress', 'Resolved', 'Closed'
    
    date_logged = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    deadline = db.Column(db.DateTime, nullable=True)

    # Relationships
    student = db.relationship('User', foreign_keys=[student_id], back_populates='complaints_filed')
    warden = db.relationship('User', foreign_keys=[warden_id], back_populates='complaints_managed')
    technician = db.relationship('User', foreign_keys=[technician_id], back_populates='complaints_assigned')
    
    status_logs = db.relationship('StatusLog', back_populates='complaint', lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"Complaint('{self.issue_type}', '{self.status}', '{self.date_logged}')"

class StatusLog(db.Model):
    __tablename__ = 'status_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    complaint_id = db.Column(db.Integer, db.ForeignKey('complaints.id'), nullable=False)
    updated_by_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    status = db.Column(db.String(20), nullable=False)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    complaint = db.relationship('Complaint', back_populates='status_logs')
    updated_by = db.relationship('User', foreign_keys=[updated_by_id])

    def __repr__(self):
        return f"StatusLog('Complaint {self.complaint_id}', '{self.status}', '{self.updated_at}')"