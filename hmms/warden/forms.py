from flask_wtf import FlaskForm
from wtforms import SelectField, SubmitField, DateField
from wtforms.validators import DataRequired

class AssignTechnicianForm(FlaskForm):
    """
    Form for wardens to assign a technician and set a deadline for a complaint.
    """
    # The 'choices' for the technician dropdown will be populated dynamically in the route
    technician = SelectField('Technician', coerce=int, validators=[DataRequired()])
    deadline = DateField('Deadline', format='%Y-%m-%d', validators=[DataRequired()])
    submit = SubmitField('Assign & Set Deadline')