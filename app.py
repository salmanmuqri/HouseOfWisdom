from flask import Flask, render_template, redirect, url_for, flash, session
from flask_login import LoginManager, login_required, current_user
import os
from database import init_db
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.members import members_bp
from routes.books import books_bp
from routes.transactions import transactions_bp
from routes.entries import entries_bp

# Import formatting functions to make them available in templates
from models import format_datetime_for_display, format_date_for_display, format_time_only_for_display

app = Flask(__name__)
app.config['SECRET_KEY'] = 'library-management-secret-key-2024'
app.config['DATABASE'] = 'library.db'

# Make formatting functions available in all templates
app.jinja_env.globals.update(
    format_datetime_for_display=format_datetime_for_display,
    format_date_for_display=format_date_for_display,
    format_time_only_for_display=format_time_only_for_display
)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access the library system.'

@login_manager.user_loader
def load_user(user_id):
    from models import Admin
    return Admin.get(int(user_id))

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(dashboard_bp, url_prefix='/')
app.register_blueprint(members_bp, url_prefix='/members')
app.register_blueprint(books_bp, url_prefix='/books')
app.register_blueprint(transactions_bp, url_prefix='/transactions')
app.register_blueprint(entries_bp, url_prefix='/entries')

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard'))
    return redirect(url_for('auth.login'))

if __name__ == '__main__':
    # Initialize database
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)