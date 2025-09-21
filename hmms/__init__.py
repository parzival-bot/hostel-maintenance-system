from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
import os

# Initialize extensions
db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
login_manager.login_view = 'auth.login_student' 
login_manager.login_message_category = 'info'
migrate = Migrate()

def create_app(config_class=Config):
    """
    Creates and configures an instance of the Flask application.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)

    # --- DATABASE CREATION LOGIC ---
    # This block will automatically create the database if it doesn't exist.
    db_url = app.config['SQLALCHEMY_DATABASE_URI']
    if db_url.startswith("postgresql"):
        from sqlalchemy import create_engine
        from sqlalchemy.engine.url import make_url
        from sqlalchemy_utils import database_exists, create_database
        
        url_obj = make_url(db_url)
        engine = create_engine(db_url)
        
        if not database_exists(engine.url):
            print(f"Database '{url_obj.database}' does not exist. Creating it now...")
            # We need to install sqlalchemy-utils for this to work
            # pip install sqlalchemy-utils
            create_database(engine.url)
            print("Database created successfully.")
        else:
            print(f"Database '{url_obj.database}' already exists.")

    # Initialize extensions with the app
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        # Import and register Blueprints
        from hmms.routes import main_bp
        app.register_blueprint(main_bp)

        from hmms.auth.routes import auth_bp
        app.register_blueprint(auth_bp, url_prefix='/auth')

        from hmms.student.routes import student_bp
        app.register_blueprint(student_bp, url_prefix='/student')

        from hmms.warden.routes import warden_bp
        app.register_blueprint(warden_bp, url_prefix='/warden')

        from hmms.technician.routes import technician_bp
        app.register_blueprint(technician_bp, url_prefix='/technician')

    return app