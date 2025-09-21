from flask import render_template, url_for, flash, redirect, Blueprint
from flask_login import login_user, current_user, logout_user, login_required
from hmms import db, bcrypt
from hmms.models import User
from hmms.auth.forms import (StudentRegistrationForm, WardenRegistrationForm,
                               TechnicianRegistrationForm, LoginForm)

auth_bp = Blueprint('auth', __name__)

# --- REGISTRATION ROUTES ---

@auth_bp.route("/register_student", methods=['GET', 'POST'])
def register_student():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = StudentRegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(name=form.name.data, email=form.email.data, password_hash=hashed_password, 
                    role='student', room_number=form.room_number.data, hostel_block=form.hostel_block.data)
        db.session.add(user)
        db.session.commit()
        flash('Student account created successfully! Please log in.', 'success')
        return redirect(url_for('auth.login_student'))
    return render_template('auth/register_student.html', title='Student Register', form=form)

@auth_bp.route("/register_warden", methods=['GET', 'POST'])
def register_warden():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = WardenRegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(name=form.name.data, email=form.email.data, password_hash=hashed_password, role='warden')
        db.session.add(user)
        db.session.commit()
        flash('Warden account created successfully! Please log in.', 'success')
        return redirect(url_for('auth.login_warden'))
    return render_template('auth/register_warden.html', title='Warden Register', form=form)

@auth_bp.route("/register_technician", methods=['GET', 'POST'])
def register_technician():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = TechnicianRegistrationForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(name=form.name.data, email=form.email.data, password_hash=hashed_password, 
                    role='technician', skill_specialty=form.skill_specialty.data)
        db.session.add(user)
        db.session.commit()
        flash('Technician account created successfully! Please log in.', 'success')
        return redirect(url_for('auth.login_technician'))
    return render_template('auth/register_technician.html', title='Technician Register', form=form)


# --- LOGIN ROUTES ---

@auth_bp.route("/login_student", methods=['GET', 'POST'])
def login_student():
    if current_user.is_authenticated:
        return redirect(url_for('student.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.role == 'student' and bcrypt.check_password_hash(user.password_hash, form.password.data):
            login_user(user, remember=True)
            return redirect(url_for('student.dashboard'))
        else:
            flash('Login Unsuccessful. Please check email and password.', 'danger')
    return render_template('auth/login_student.html', title='Student Login', form=form)

@auth_bp.route("/login_warden", methods=['GET', 'POST'])
def login_warden():
    if current_user.is_authenticated:
        return redirect(url_for('warden.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.role == 'warden' and bcrypt.check_password_hash(user.password_hash, form.password.data):
            login_user(user, remember=True)
            return redirect(url_for('warden.dashboard'))
        else:
            flash('Login Unsuccessful. Please check email and password.', 'danger')
    return render_template('auth/login_warden.html', title='Warden Login', form=form)

@auth_bp.route("/login_technician", methods=['GET', 'POST'])
def login_technician():
    if current_user.is_authenticated:
        return redirect(url_for('technician.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.role == 'technician' and bcrypt.check_password_hash(user.password_hash, form.password.data):
            login_user(user, remember=True)
            return redirect(url_for('technician.dashboard'))
        else:
            flash('Login Unsuccessful. Please check email and password.', 'danger')
    return render_template('auth/login_technician.html', title='Technician Login', form=form)


# --- LOGOUT ROUTE ---

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))