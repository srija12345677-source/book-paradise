from app import db
from datetime import datetime, timedelta

class Rental(db.Model):
    __tablename__ = 'rentals'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id'), nullable=False, index=True)
    rented_at = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.DateTime, default=lambda: datetime.utcnow() + timedelta(days=14))
    returned_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(50), default='active')  # active, returned, overdue
    
    def is_overdue(self):
        if self.status != 'active':
            return False
        return datetime.utcnow() > self.due_date
    
    def days_remaining(self):
        if self.status != 'active':
            return 0
        remaining = (self.due_date - datetime.utcnow()).days
        return max(0, remaining)
    
    def __repr__(self):
        return f'<Rental {self.user_id}-{self.book_id}>'
