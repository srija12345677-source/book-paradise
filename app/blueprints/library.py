from flask import Blueprint, render_template, session, redirect, url_for, flash
from app import db
from app.models.user import User
from app.models.rental import Rental
from app.models.favorite import Favorite
from app.models.review import Review
from datetime import datetime, timedelta

library_bp = Blueprint('library', __name__, url_prefix='/library')

@library_bp.route('/')
def my_library():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    user = User.query.get_or_404(user_id)
    
    # Get books in different categories
    currently_reading = Rental.query.filter_by(user_id=user_id, status='active').all()
    favorites = Favorite.query.filter_by(user_id=user_id).all()
    reading_history = Rental.query.filter_by(user_id=user_id, status='returned').order_by(Rental.returned_at.desc()).limit(10).all()
    
    return render_template('library/my_library.html',
                         user=user,
                         currently_reading=currently_reading,
                         favorites=favorites,
                         reading_history=reading_history)

@library_bp.route('/profile')
def profile():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    user = User.query.get_or_404(user_id)
    
    # Statistics
    books_rented = Rental.query.filter_by(user_id=user_id).count()
    books_returned = Rental.query.filter_by(user_id=user_id, status='returned').count()
    favorites_count = Favorite.query.filter_by(user_id=user_id).count()
    
    # Recent activity
    recent_rentals = Rental.query.filter_by(user_id=user_id).order_by(Rental.rented_at.desc()).limit(5).all()
    recent_reviews = Review.query.filter_by(user_id=user_id).order_by(Review.created_at.desc()).limit(5).all()
    
    return render_template('library/profile.html',
                         user=user,
                         books_rented=books_rented,
                         books_returned=books_returned,
                         favorites_count=favorites_count,
                         recent_rentals=recent_rentals,
                         recent_reviews=recent_reviews)
