from hmms import create_app, db, bcrypt
from hmms.models import User, Complaint
from datetime import datetime, timedelta

# This script needs to be run in the context of the Flask application
# so it can access the database and other extensions.
app = create_app()

with app.app_context():
    # Drop all tables and recreate them to start fresh
    db.drop_all()
    db.create_all()

    # --- Create Users ---
    
    # Students
    student1_pass = bcrypt.generate_password_hash('password').decode('utf-8')
    student1 = User(name='Alice Johnson', email='alice@student.com', password_hash=student1_pass, role='student', room_number='A-201', hostel_block='A')
    
    student2_pass = bcrypt.generate_password_hash('password').decode('utf-8')
    student2 = User(name='Bob Williams', email='bob@student.com', password_hash=student2_pass, role='student', room_number='B-105', hostel_block='B')

    # Warden
    warden_pass = bcrypt.generate_password_hash('password').decode('utf-8')
    warden = User(name='Carol Davis', email='carol@warden.com', password_hash=warden_pass, role='warden')

    # Technicians
    tech1_pass = bcrypt.generate_password_hash('password').decode('utf-8')
    tech1 = User(name='Dave Miller', email='dave@tech.com', password_hash=tech1_pass, role='technician', skill_specialty='Plumbing')

    tech2_pass = bcrypt.generate_password_hash('password').decode('utf-8')
    tech2 = User(name='Eve Brown', email='eve@tech.com', password_hash=tech2_pass, role='technician', skill_specialty='Electrical')
    
    db.session.add_all([student1, student2, warden, tech1, tech2])
    db.session.commit() # Commit users so they get IDs

    # --- Create Complaints ---

    # A new complaint, ready to be assigned
    complaint1 = Complaint(
        issue_type='Plumbing', 
        description='The faucet in the bathroom is leaking constantly.', 
        priority='High',
        student_id=student1.id
    )

    # A complaint that has already been assigned
    complaint2 = Complaint(
        issue_type='Electrical', 
        description='The main light in the room is flickering.', 
        priority='Medium', 
        status='Assigned',
        student_id=student2.id,
        warden_id=warden.id,
        technician_id=tech2.id,
        deadline=datetime.utcnow() + timedelta(days=3)
    )

    # A complaint that is in progress
    complaint3 = Complaint(
        issue_type='Plumbing', 
        description='The shower drain is completely clogged.', 
        priority='High',
        status='In Progress',
        student_id=student1.id,
        warden_id=warden.id,
        technician_id=tech1.id,
        deadline=datetime.utcnow() + timedelta(days=2)
    )

    # A resolved complaint
    complaint4 = Complaint(
        issue_type='Internet', 
        description='Wi-Fi connection is very unstable and keeps dropping.', 
        priority='Low',
        status='Resolved',
        student_id=student2.id,
        warden_id=warden.id,
        technician_id=tech2.id,
        deadline=datetime.utcnow() + timedelta(days=5)
    )

    db.session.add_all([complaint1, complaint2, complaint3, complaint4])
    db.session.commit()

    print('Database has been seeded with sample data!')