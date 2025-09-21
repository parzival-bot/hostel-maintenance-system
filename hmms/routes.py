from flask import Blueprint, render_template

# A Blueprint is a way to organize a group of related views and other code.
# We are creating a blueprint for our main, non-user-specific routes.
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@main_bp.route('/index')
def index():
    """
    Renders the main landing page of the application.
    This page will have links to the different login portals.
    """
    return render_template('index.html')