from flask import render_template
from app import app
import json

@app.route('/')
@app.route('/index')
def index():
    with open('books.json') as f:
        books = json.load(f)
    return render_template('index.html', title='Home', books=books)

@app.route('/books/<int:book_id>')
def book(book_id):
    with open('books.json') as f:
        books = json.load(f)

    selected_book = None
    for b in books:
        if b['id'] == book_id:
            selected_book = b
            break

    return render_template('book.html', title=selected_book['title'], book=selected_book)
