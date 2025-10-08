from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models import Member

members_bp = Blueprint('members', __name__)

@members_bp.route('/')
@login_required
def list_members():
    search_query = request.args.get('search', '')
    if search_query:
        members = Member.search(search_query)
    else:
        members = Member.get_all()
    return render_template('members.html', members=members, search_query=search_query)

@members_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_member():
    if request.method == 'POST':
        card_number = request.form['card_number']
        name = request.form['name']
        branch = request.form['branch']
        year = request.form['year']
        class_name = request.form['class']
        phone = request.form['phone']
        email = request.form['email']
        address = request.form['address']
        member_type = request.form['member_type']
        
        if Member.create(card_number, name, branch, year, class_name, phone, email, address, member_type, current_user.id):
            flash('Member added successfully!', 'success')
            return redirect(url_for('members.list_members'))
        else:
            flash('Card number already exists!', 'error')
    
    return render_template('add_member.html')

@members_bp.route('/edit/<int:member_id>', methods=['GET', 'POST'])
@login_required
def edit_member(member_id):
    member = Member.get_by_id(member_id)
    if not member:
        flash('Member not found!', 'error')
        return redirect(url_for('members.list_members'))
    
    if request.method == 'POST':
        card_number = request.form['card_number']
        name = request.form['name']
        branch = request.form['branch']
        year = request.form['year']
        class_name = request.form['class']
        phone = request.form['phone']
        email = request.form['email']
        address = request.form['address']
        member_type = request.form['member_type']
        
        if Member.update(member_id, card_number, name, branch, year, class_name, phone, email, address, member_type):
            flash('Member updated successfully!', 'success')
        else:
            flash('Error updating member (card number might already exist)!', 'error')
        return redirect(url_for('members.list_members'))
    
    return render_template('edit_member.html', member=member)

@members_bp.route('/api/search')
@login_required
def api_search():
    query = request.args.get('q', '')
    members = Member.search(query)
    return jsonify([{
        'id': member['id'],
        'card_number': member['card_number'],
        'name': member['name'],
        'branch': member['branch']
    } for member in members])