from flask import render_template, redirect, url_for, flash, Blueprint
from flask_login import login_required, current_user
from hmms import db
from hmms.models import Complaint
from hmms.student.forms import ComplaintForm

# Create a Blueprint for the student module
student_bp = Blueprint('student', __name__)

@student_bp.route("/dashboard")
@login_required
def dashboard():
    """
    Displays the student's dashboard with a list of all their complaints.
    """
    # Query the database for all complaints filed by the current logged-in student
    complaints = Complaint.query.filter_by(student_id=current_user.id)\
                                .order_by(Complaint.date_logged.desc()).all()
    return render_template('student/dashboard.html', title='My Dashboard', complaints=complaints)

@student_bp.route("/create_complaint", methods=['GET', 'POST'])
@login_required
def create_complaint():
    """
    Handles the creation of a new complaint.
    Displays the form on GET request and processes it on POST request.
    """
    form = ComplaintForm()
    if form.validate_on_submit():
        # Create a new Complaint object from the form data
        complaint = Complaint(
            issue_type=form.issue_type.data,
            description=form.description.data,
            priority=form.priority.data,
            student_id=current_user.id  # Assign the complaint to the current student
        )
        db.session.add(complaint)
        db.session.commit()
        flash('Your complaint has been submitted successfully!', 'success')
        return redirect(url_for('student.dashboard')) # Redirect back to the dashboard
        
    return render_template('student/create_complaint.html', title='New Complaint', form=form)