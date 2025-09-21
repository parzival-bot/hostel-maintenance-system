from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired

class ComplaintForm(FlaskForm):
    """
    Form for students to submit a new maintenance complaint.
    """
    issue_type = SelectField('Category', 
        choices=[
            ('Electrical', 'Electrical'), 
            ('Plumbing', 'Plumbing'), 
            ('Carpentry', 'Carpentry'),
            ('HVAC', 'HVAC'),
            ('Internet', 'Internet'),
            ('Other', 'Other')
        ], 
        validators=[DataRequired()])
    
    description = TextAreaField('Description', validators=[DataRequired()])
    
    priority = SelectField('Priority', 
        choices=[
            ('Low', 'Low'), 
            ('Medium', 'Medium'), 
            ('High', 'High')
        ], 
        validators=[DataRequired()])
        
    submit = SubmitField('Submit Request')