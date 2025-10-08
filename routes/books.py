from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models import Book

books_bp = Blueprint('books', __name__)

@books_bp.route('/')
@login_required
def list_books():
    search_query = request.args.get('search', '')
    if search_query:
        books = Book.search(search_query)
    else:
        books = Book.get_all()
    return render_template('books.html', books=books, search_query=search_query)

@books_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        publisher = request.form['publisher']
        year = int(request.form['year']) if request.form['year'] else None
        isbn = request.form['isbn']
        shelf_location = request.form['shelf_location']
        total_copies = int(request.form['total_copies'])
        
        Book.create(title, author, publisher, year, isbn, shelf_location, total_copies, current_user.id)
        flash('Book added successfully!', 'success')
        return redirect(url_for('books.list_books'))
    
    return render_template('add_book.html')

@books_bp.route('/edit/<int:book_id>', methods=['GET', 'POST'])
@login_required
def edit_book(book_id):
    book = Book.get_by_id(book_id)
    if not book:
        flash('Book not found!', 'error')
        return redirect(url_for('books.list_books'))
    
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        publisher = request.form['publisher']
        year = int(request.form['year']) if request.form['year'] else None
        isbn = request.form['isbn']
        shelf_location = request.form['shelf_location']
        total_copies = int(request.form['total_copies'])
        
        if Book.update(book_id, title, author, publisher, year, isbn, shelf_location, total_copies):
            flash('Book updated successfully!', 'success')
        else:
            flash('Error updating book!', 'error')
        return redirect(url_for('books.list_books'))
    
    return render_template('edit_book.html', book=book)

@books_bp.route('/api/search')
@login_required
def api_search():
    query = request.args.get('q', '')
    books = Book.search(query)
    return jsonify([{
        'id': book['id'],
        'title': book['title'],
        'author': book['author'],
        'available_copies': book['available_copies']
    } for book in books if book['available_copies'] > 0])