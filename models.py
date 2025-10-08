import sqlite3
from datetime import datetime, date, timedelta
import hashlib
import pytz
from flask_login import UserMixin
from database import get_db_connection

# Set timezone to India Standard Time
IST = pytz.timezone('Asia/Kolkata')

def format_datetime_for_display(dt_string):
    """Convert UTC datetime string to DD-MM-YYYY HH:MM AM/PM IST format"""
    if not dt_string:
        return '-'
    try:
        # Parse the datetime string
        if '.' in dt_string:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S.%f')
        else:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S')
        
        # Localize as UTC and convert to IST
        dt_utc = pytz.UTC.localize(dt)
        dt_ist = dt_utc.astimezone(IST)
        
        return dt_ist.strftime('%d-%m-%Y %I:%M %p')
    except:
        return dt_string

def format_date_for_display(date_string):
    """Convert date string to DD-MM-YYYY format"""
    if not date_string:
        return '-'
    try:
        dt = datetime.strptime(date_string, '%Y-%m-%d')
        return dt.strftime('%d-%m-%Y')
    except:
        return date_string

def format_time_only_for_display(dt_string):
    """Convert UTC datetime string to HH:MM AM/PM IST format"""
    if not dt_string:
        return '-'
    try:
        # Parse the datetime string
        if '.' in dt_string:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S.%f')
        else:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S')
        
        # Localize as UTC and convert to IST
        dt_utc = pytz.UTC.localize(dt)
        dt_ist = dt_utc.astimezone(IST)
        
        return dt_ist.strftime('%I:%M %p')
    except:
        return dt_string

def format_datetime(dt_string):
    """Convert datetime string to DD-MM-YYYY HH:MM AM/PM format"""
    if not dt_string:
        return '-'
    try:
        # Parse the datetime string
        if '.' in dt_string:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S.%f')
        else:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S')
        
        # Convert to IST timezone
        dt = pytz.UTC.localize(dt).astimezone(IST)
        return dt.strftime('%d-%m-%Y %I:%M %p')
    except:
        return dt_string

def format_date(date_string):
    """Convert date string to DD-MM-YYYY format"""
    if not date_string:
        return '-'
    try:
        dt = datetime.strptime(date_string, '%Y-%m-%d')
        return dt.strftime('%d-%m-%Y')
    except:
        return date_string

def format_time_only(dt_string):
    """Convert datetime string to HH:MM AM/PM format only"""
    if not dt_string:
        return '-'
    try:
        # Parse the datetime string
        if '.' in dt_string:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S.%f')
        else:
            dt = datetime.strptime(dt_string, '%Y-%m-%d %H:%M:%S')
        
        # Convert to IST timezone
        dt = pytz.UTC.localize(dt).astimezone(IST)
        return dt.strftime('%I:%M %p')
    except:
        return dt_string
class Admin(UserMixin):
    def __init__(self, id, username, name):
        self.id = id
        self.username = username
        self.name = name
    
    @staticmethod
    def get(user_id):
        conn = get_db_connection()
        admin = conn.execute(
            'SELECT id, username, name FROM admins WHERE id = ?',
            (user_id,)
        ).fetchone()
        conn.close()
        
        if admin:
            return Admin(admin['id'], admin['username'], admin['name'])
        return None
    
    @staticmethod
    def create_admin(username, password, name, created_by_admin_id):
        """Create a new admin account"""
        conn = get_db_connection()
        try:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            conn.execute(
                'INSERT INTO admins (username, password, name) VALUES (?, ?, ?)',
                (username, password_hash, name)
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    @staticmethod
    def authenticate(username, password):
        conn = get_db_connection()
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        admin = conn.execute(
            'SELECT id, username, name FROM admins WHERE username = ? AND password = ?',
            (username, password_hash)
        ).fetchone()
        conn.close()
        
        if admin:
            return Admin(admin['id'], admin['username'], admin['name'])
        return None

class Member:
    @staticmethod
    def create(card_number, name, branch, year, class_name, phone, email, address, member_type, created_by):
        conn = get_db_connection()
        try:
            conn.execute(
                'INSERT INTO members (card_number, name, branch, year, class, phone, email, address, member_type, created_by) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
                (card_number, name, branch, year, class_name, phone, email, address, member_type, created_by)
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    @staticmethod
    def get_all():
        conn = get_db_connection()
        members = conn.execute(
            'SELECT * FROM members ORDER BY created_at DESC'
        ).fetchall()
        conn.close()
        return members
    
    @staticmethod
    def get_by_card(card_number):
        conn = get_db_connection()
        member = conn.execute(
            'SELECT * FROM members WHERE card_number = ?',
            (card_number,)
        ).fetchone()
        conn.close()
        return member
    
    @staticmethod
    def search(query):
        conn = get_db_connection()
        members = conn.execute(
            'SELECT * FROM members WHERE card_number LIKE ? OR name LIKE ? ORDER BY name',
            (f'%{query}%', f'%{query}%')
        ).fetchall()
        conn.close()
        return members
    
    @staticmethod
    def get_by_id(member_id):
        conn = get_db_connection()
        member = conn.execute(
            'SELECT * FROM members WHERE id = ?',
            (member_id,)
        ).fetchone()
        conn.close()
        return member
    
    @staticmethod
    def update(member_id, card_number, name, branch, year, class_name, phone, email, address, member_type):
        conn = get_db_connection()
        try:
            conn.execute(
                'UPDATE members SET card_number = ?, name = ?, branch = ?, year = ?, class = ?, phone = ?, email = ?, address = ?, member_type = ? WHERE id = ?',
                (card_number, name, branch, year, class_name, phone, email, address, member_type, member_id)
            )
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

class Book:
    @staticmethod
    def create(title, author, publisher, year, isbn, shelf_location, total_copies, created_by):
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO books (title, author, publisher, year, isbn, shelf_location, total_copies, available_copies, created_by) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)',
            (title, author, publisher, year, isbn, shelf_location, total_copies, total_copies, created_by)
        )
        conn.commit()
        conn.close()
        return True
    
    @staticmethod
    def get_all():
        conn = get_db_connection()
        books = conn.execute(
            'SELECT * FROM books ORDER BY title'
        ).fetchall()
        conn.close()
        return books
    
    @staticmethod
    def search(query):
        conn = get_db_connection()
        books = conn.execute(
            'SELECT * FROM books WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ? ORDER BY title',
            (f'%{query}%', f'%{query}%', f'%{query}%')
        ).fetchall()
        conn.close()
        return books
    
    @staticmethod
    def get_by_id(book_id):
        conn = get_db_connection()
        book = conn.execute(
            'SELECT * FROM books WHERE id = ?',
            (book_id,)
        ).fetchone()
        conn.close()
        return book
    
    @staticmethod
    def update(book_id, title, author, publisher, year, isbn, shelf_location, total_copies):
        conn = get_db_connection()
        try:
            # Get current book info
            current_book = conn.execute('SELECT total_copies, available_copies FROM books WHERE id = ?', (book_id,)).fetchone()
            if not current_book:
                return False
            
            # Calculate new available copies
            issued_copies = current_book['total_copies'] - current_book['available_copies']
            new_available_copies = max(0, total_copies - issued_copies)
            
            conn.execute(
                'UPDATE books SET title = ?, author = ?, publisher = ?, year = ?, isbn = ?, shelf_location = ?, total_copies = ?, available_copies = ? WHERE id = ?',
                (title, author, publisher, year, isbn, shelf_location, total_copies, new_available_copies, book_id)
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error updating book: {e}")
            return False
        finally:
            conn.close()
    
    @staticmethod
    def get_available():
        conn = get_db_connection()
        books = conn.execute(
            'SELECT * FROM books WHERE available_copies > 0 ORDER BY title'
        ).fetchall()
        conn.close()
        return books

class Transaction:
    @staticmethod
    def get_member_active_books(member_id):
        """Get count of active regular books (not same-day returns) for a member"""
        conn = get_db_connection()
        count = conn.execute(
            'SELECT COUNT(*) as count FROM transactions WHERE member_id = ? AND status = "issued" AND same_day_return = 0',
            (member_id,)
        ).fetchone()
        conn.close()
        return count['count'] if count else 0
    
    @staticmethod
    def issue_book(member_id, book_id, due_date, issued_by, same_day_return=False):
        conn = get_db_connection()
        try:
            # Check member's current active regular books (not same-day returns)
            if not same_day_return:
                active_books = Transaction.get_member_active_books(member_id)
                if active_books >= 2:
                    return False, "Member already has 2 regular books issued. Can only issue same-day return books."
            
            # Check if book is available
            book = conn.execute('SELECT available_copies FROM books WHERE id = ?', (book_id,)).fetchone()
            if book and book['available_copies'] > 0:
                # Create transaction
                conn.execute(
                    'INSERT INTO transactions (member_id, book_id, due_date, issued_by, same_day_return) VALUES (?, ?, ?, ?, ?)',
                    (member_id, book_id, due_date, issued_by, 1 if same_day_return else 0)
                )
                # Update available copies
                conn.execute(
                    'UPDATE books SET available_copies = available_copies - 1 WHERE id = ?',
                    (book_id,)
                )
                conn.commit()
                return True, "Book issued successfully!"
            return False, "Book is not available!"
        except Exception as e:
            conn.rollback()
            print(f"Error issuing book: {e}")
            return False, f"Error issuing book: {str(e)}"
        finally:
            conn.close()
    
    @staticmethod
    def return_book(transaction_id, returned_by):
        conn = get_db_connection()
        try:
            # Get transaction details
            transaction = conn.execute(
                'SELECT * FROM transactions WHERE id = ? AND status = "issued"',
                (transaction_id,)
            ).fetchone()
            
            if transaction:
                # Calculate fine
                due_date = datetime.strptime(transaction['due_date'], '%Y-%m-%d').date()
                today = date.today()
                fine = max(0, (today - due_date).days) * 2  # ₹2 per day
                
                # Update transaction
                conn.execute(
                    'UPDATE transactions SET return_date = CURRENT_TIMESTAMP, fine_amount = ?, status = "returned", returned_by = ? WHERE id = ?',
                    (fine, returned_by, transaction_id)
                )
                
                # Update available copies
                conn.execute(
                    'UPDATE books SET available_copies = available_copies + 1 WHERE id = ?',
                    (transaction['book_id'],)
                )
                
                conn.commit()
                return fine
            return None
        finally:
            conn.close()
    
    @staticmethod
    def get_active():
        conn = get_db_connection()
        transactions = conn.execute('''
            SELECT t.*, m.name as member_name, m.card_number, b.title as book_title, b.author
            FROM transactions t
            JOIN members m ON t.member_id = m.id
            JOIN books b ON t.book_id = b.id
            WHERE t.status = "issued"
            ORDER BY t.due_date
        ''').fetchall()
        conn.close()
        return transactions
    
    @staticmethod
    def get_overdue():
        conn = get_db_connection()
        transactions = conn.execute('''
            SELECT t.*, m.name as member_name, m.card_number, b.title as book_title, b.author,
                   CAST((julianday('now') - julianday(t.due_date)) AS INTEGER) as days_overdue
            FROM transactions t
            JOIN members m ON t.member_id = m.id
            JOIN books b ON t.book_id = b.id
            WHERE t.status = "issued" AND t.due_date < date('now')
            ORDER BY t.due_date
        ''').fetchall()
        conn.close()
        return transactions

class EntryLog:
    @staticmethod
    def log_entry(card_number):
        conn = get_db_connection()
        # Get member name
        member = conn.execute('SELECT name FROM members WHERE card_number = ?', (card_number,)).fetchone()
        member_name = member['name'] if member else 'Unknown'
        
        conn.execute(
            'INSERT INTO entry_logs (card_number, member_name) VALUES (?, ?)',
            (card_number, member_name)
        )
        conn.commit()
        conn.close()
        return member_name
    
    @staticmethod
    def get_today():
        conn = get_db_connection()
        logs = conn.execute('''
            SELECT * FROM entry_logs 
            WHERE date(entry_time) = date('now')
            ORDER BY entry_time DESC
        ''').fetchall()
        conn.close()
        return logs
    
    @staticmethod
    def get_recent(limit=50):
        conn = get_db_connection()
        logs = conn.execute('''
            SELECT * FROM entry_logs 
            ORDER BY entry_time DESC
            LIMIT ?
        ''', (limit,)).fetchall()
        conn.close()
        return logs
    
    @staticmethod
    def get_by_date(target_date):
        conn = get_db_connection()
        logs = conn.execute('''
            SELECT * FROM entry_logs 
            WHERE date(entry_time) = ?
            ORDER BY entry_time DESC
        ''', (target_date,)).fetchall()
        conn.close()
        return logs