from flask import Blueprint, render_template
from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from models import Member, Book, Transaction, EntryLog, format_time_only_for_display
from datetime import date

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
@login_required
def dashboard():
    # Get statistics
    stats = {
        'total_members': len(Member.get_all()),
        'total_books': len(Book.get_all()),
        'active_transactions': len(Transaction.get_active()),
        'overdue_books': len(Transaction.get_overdue()),
        'today_entries': len(EntryLog.get_today())
    }
    
    # Get recent activity
    recent_entries = EntryLog.get_recent(10)
    overdue_transactions = Transaction.get_overdue()
    
    return render_template('dashboard.html', 
                         stats=stats, 
                         recent_entries=recent_entries,
                         overdue_transactions=overdue_transactions)
@dashboard_bp.route('/dashboard/api/stats')
@login_required
def api_stats():
    stats = {
        'total_members': len(Member.get_all()),
        'total_books': len(Book.get_all()),
        'active_transactions': len(Transaction.get_active()),
        'overdue_books': len(Transaction.get_overdue()),
        'today_entries': len(EntryLog.get_today())
    }
    
    recent_entries = EntryLog.get_recent(10)
    
    return jsonify({
        **stats,
        'recent_entries': [{
            'card_number': entry['card_number'],
            'member_name': entry['member_name'],
            'entry_time': entry['entry_time'],
            'formatted_time': format_time_only_for_display(entry['entry_time'])
        } for entry in recent_entries]
    })