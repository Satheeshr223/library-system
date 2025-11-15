from flask import Flask, jsonify, request
from flask_cors import CORS
from models import db, Book, Member, Loan
import os

app = Flask(__name__)
CORS(app)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'db.sqlite3')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.before_first_request
def create_tables():
    db.create_all()

# --- Book routes ---
@app.route('/api/books', methods=['GET'])
def list_books():
    q = request.args.get('q', '')
    if q:
        books = Book.query.filter((Book.title.contains(q)) | (Book.author.contains(q))).all()
    else:
        books = Book.query.all()
    return jsonify([b.to_dict() for b in books])

@app.route('/api/books', methods=['POST'])
def create_book():
    data = request.json
    book = Book(title=data['title'], author=data['author'], isbn=data.get('isbn'), copies=data.get('copies',1))
    db.session.add(book)
    db.session.commit()
    return jsonify(book.to_dict()), 201

@app.route('/api/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.json
    book = Book.query.get_or_404(book_id)
    book.title = data.get('title', book.title)
    book.author = data.get('author', book.author)
    book.isbn = data.get('isbn', book.isbn)
    book.copies = data.get('copies', book.copies)
    db.session.commit()
    return jsonify(book.to_dict())

@app.route('/api/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return jsonify({'message': 'deleted'})

# --- Member routes ---
@app.route('/api/members', methods=['GET'])
def list_members():
    members = Member.query.all()
    return jsonify([m.to_dict() for m in members])

@app.route('/api/members', methods=['POST'])
def create_member():
    data = request.json
    member = Member(name=data['name'], email=data['email'])
    db.session.add(member)
    db.session.commit()
    return jsonify(member.to_dict()), 201

# --- Loan routes (borrow/return) ---
@app.route('/api/loans', methods=['POST'])
def borrow_book():
    data = request.json
    book = Book.query.get_or_404(data['book_id'])
    member = Member.query.get_or_404(data['member_id'])
    if book.copies < 1:
        return jsonify({'error':'No copies available'}), 400
    book.copies -= 1
    loan = Loan(book=book, member=member)
    db.session.add(loan)
    db.session.commit()
    return jsonify(loan.to_dict()), 201

@app.route('/api/loans/<int:loan_id>/return', methods=['POST'])
def return_book(loan_id):
    loan = Loan.query.get_or_404(loan_id)
    if loan.returned_on:
        return jsonify({'error':'Already returned'}), 400
    loan.returned_on = __import__('datetime').datetime.utcnow()
    loan.book.copies += 1
    db.session.commit()
    return jsonify(loan.to_dict())

@app.route('/api/loans', methods=['GET'])
def list_loans():
    loans = Loan.query.all()
    return jsonify([l.to_dict() for l in loans])

if __name__ == '__main__':
    app.run(debug=True)
