from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from models import Admin

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/create-admin', methods=['GET', 'POST'])
@login_required
def create_admin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        name = request.form['name']
        
        if Admin.create_admin(username, password, name, current_user.id):
            flash(f'Admin "{name}" created successfully!', 'success')
            return redirect(url_for('dashboard.dashboard'))
        else:
            flash('Username already exists!', 'error')
    
    return render_template('create_admin.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard'))
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        admin = Admin.authenticate(username, password)
        if admin:
            login_user(admin)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard.dashboard'))
        else:
            flash('Invalid username or password.', 'error')
    
    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))