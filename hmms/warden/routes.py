from flask import render_template, redirect, url_for, flash, Blueprint, request
from flask_login import login_required, current_user
from hmms import db
from hmms.models import Complaint, User
from hmms.warden.forms import AssignTechnicianForm

# Create a Blueprint for the warden module
warden_bp = Blueprint('warden', __name__)

@warden_bp.route("/dashboard")
@login_required
def dashboard():
    """
    Displays the warden's dashboard with a list of all complaints.
    """
    # Create an instance of the assignment form
    form = AssignTechnicianForm()
    
    # Dynamically populate the technician choices in the form's dropdown menu.
    # We query for all users with the 'technician' role.
    form.technician.choices = [(user.id, user.name) for user in User.query.filter_by(role='technician').all()]

    # Query the database for all complaints, showing the most recent ones first.
    complaints = Complaint.query.order_by(Complaint.date_logged.desc()).all()
    
    return render_template('warden/dashboard.html', title='Warden Dashboard', complaints=complaints, form=form)

@warden_bp.route("/assign/<int:complaint_id>", methods=['POST'])
@login_required
def assign_technician(complaint_id):
    """
    Handles the form submission for assigning a technician to a complaint.
    """
    complaint = Complaint.query.get_or_404(complaint_id)
    form = AssignTechnicianForm()
    
    # We must populate choices here as well to validate the form submission
    form.technician.choices = [(user.id, user.name) for user in User.query.filter_by(role='technician').all()]

    if form.validate_on_submit():
        # Update the complaint record with the assigned technician, deadline, and new status
        complaint.technician_id = form.technician.data
        complaint.deadline = form.deadline.data
        complaint.status = 'Assigned'
        complaint.warden_id = current_user.id # Track which warden assigned it
        db.session.commit()
        flash('The complaint has been assigned successfully!', 'success')
    else:
        # If the form fails validation for some reason (e.g., no deadline)
        flash('Could not assign technician. Please check the form.', 'danger')

    return redirect(url_for('warden.dashboard'))