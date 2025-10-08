from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models import Transaction, Member, Book
from datetime import date, timedelta, datetime

transactions_bp = Blueprint('transactions', __name__)

@transactions_bp.route('/')
@login_required
def list_transactions():
    active_transactions = Transaction.get_active()
    overdue_transactions = Transaction.get_overdue()
    return render_template('transactions.html', 
                         active_transactions=active_transactions,
                         overdue_transactions=overdue_transactions)

@transactions_bp.route('/issue', methods=['GET', 'POST'])
@login_required
def issue_book():
    if request.method == 'POST':
        member_id = request.form['member_id']
        book_id = request.form['book_id']
        same_day_return = 'same_day_return' in request.form
        
        # If same day return, set due date to today
        if same_day_return:
            due_date = date.today()
        else:
            due_date_str = request.form['due_date']
            # Parse the due date
            try:
                due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
            except ValueError:
                flash('Invalid due date format!', 'error')
                return redirect(url_for('transactions.list_transactions'))
        
        success, message = Transaction.issue_book(member_id, book_id, due_date, current_user.id, same_day_return)
        if success:
            flash(message, 'success')
        else:
            flash(message, 'error')
        return redirect(url_for('transactions.list_transactions'))
    
    return render_template('issue_book.html')

@transactions_bp.route('/return/<int:transaction_id>')
@login_required
def return_book(transaction_id):
    fine = Transaction.return_book(transaction_id, current_user.id)
    if fine is not None:
        if fine > 0:
            flash(f'Book returned successfully! Fine: ₹{fine}', 'warning')
        else:
            flash('Book returned successfully!', 'success')
    else:
        flash('Transaction not found!', 'error')
    
    return redirect(url_for('transactions.list_transactions'))