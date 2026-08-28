from app import db
from datetime import datetime

class StudyBooking(db.Model):
    __tablename__ = 'study_bookings'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    date = db.Column(db.Date, nullable=False, index=True)
    time_slot = db.Column(db.String(50), nullable=False)  # e.g., "09:00-11:00"
    seat = db.Column(db.String(10), nullable=False)  # e.g., "A1", "B5"
    status = db.Column(db.String(50), default='confirmed')  # confirmed, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<StudyBooking {self.user_id}-{self.date}>'
