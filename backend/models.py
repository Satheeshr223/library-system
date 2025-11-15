from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(120), nullable=False)
    isbn = db.Column(db.String(50), unique=True, nullable=True)
    copies = db.Column(db.Integer, default=1)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "author": self.author, "isbn": self.isbn, "copies": self.copies}

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

class Loan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('book.id'))
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'))
    borrowed_on = db.Column(db.DateTime, default=datetime.utcnow)
    returned_on = db.Column(db.DateTime, nullable=True)

    book = db.relationship('Book')
    member = db.relationship('Member')

    def to_dict(self):
        return {
            "id": self.id,
            "book": self.book.to_dict() if self.book else None,
            "member": self.member.to_dict() if self.member else None,
            "borrowed_on": self.borrowed_on.isoformat(),
            "returned_on": self.returned_on.isoformat() if self.returned_on else None
        }
