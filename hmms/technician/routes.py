from flask import render_template, redirect, url_for, flash, Blueprint
from flask_login import login_required, current_user
from hmms import db
from hmms.models import Complaint

# Create a Blueprint for the technician module
technician_bp = Blueprint('technician', __name__)

@technician_bp.route("/dashboard")
@login_required
def dashboard():
    """
    Displays the technician's dashboard with a list of their assigned complaints.
    """
    # Query for complaints specifically assigned to the currently logged-in technician
    complaints = Complaint.query.filter_by(technician_id=current_user.id)\
                                .order_by(Complaint.deadline.asc()).all()
    return render_template('technician/dashboard.html', title='My Tasks', complaints=complaints)

@technician_bp.route("/update_status/<int:complaint_id>/<new_status>", methods=['POST'])
@login_required
def update_status(complaint_id, new_status):
    """
    Updates the status of a complaint.
    This single route can handle multiple status changes.
    """
    # A list of valid statuses a technician is allowed to set
    allowed_statuses = ['In Progress', 'Resolved']
    if new_status not in allowed_statuses:
        flash('Invalid status update.', 'danger')
        return redirect(url_for('technician.dashboard'))

    complaint = Complaint.query.get_or_404(complaint_id)

    # Security check: Ensure the technician is updating a complaint assigned to them
    if complaint.technician_id != current_user.id:
        flash('You are not authorized to update this complaint.', 'danger')
        return redirect(url_for('technician.dashboard'))

    complaint.status = new_status
    db.session.commit()
    flash(f'Complaint status has been updated to "{new_status}".', 'success')
    return redirect(url_for('technician.dashboard'))