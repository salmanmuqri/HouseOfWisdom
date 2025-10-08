from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required
from models import EntryLog, Member
from datetime import date

entries_bp = Blueprint('entries', __name__)

@entries_bp.route('/')
@login_required
def list_entries():
    selected_date = request.args.get('date')
    filtered_entries = []
    
    if selected_date:
        filtered_entries = EntryLog.get_by_date(selected_date)
    
    today_entries = EntryLog.get_today()
    recent_entries = EntryLog.get_recent(100)
    
    return render_template('entries.html', 
                         today_entries=today_entries,
                         recent_entries=recent_entries,
                         selected_date=selected_date,
                         filtered_entries=filtered_entries)

@entries_bp.route('/kiosk')
def kiosk():
    return render_template('entry_kiosk.html')

@entries_bp.route('/api/log', methods=['POST'])
def log_entry():
    card_number = request.json.get('card_number')
    if not card_number:
        return jsonify({'success': False, 'message': 'Card number required'})
    
    # Verify member exists
    member = Member.get_by_card(card_number)
    if not member:
        return jsonify({'success': False, 'message': 'Invalid card number'})
    
    member_name = EntryLog.log_entry(card_number)
    return jsonify({
        'success': True, 
        'message': f'Welcome {member_name}!',
        'member_name': member_name
    })