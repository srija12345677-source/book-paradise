from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models.rental import Rental
from app.models.book import Book
from app.models.user import User
from datetime import datetime, timedelta

rentals_bp = Blueprint('rentals', __name__, url_prefix='/rentals')

@rentals_bp.route('/rent/<int:book_id>', methods=['GET', 'POST'])
def rent_book(book_id):
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in to rent books', 'error')
        return redirect(url_for('auth.login'))
    
    book = Book.query.get_or_404(book_id)
    user = User.query.get(user_id)
    
    if request.method == 'POST':
        if not book.available:
            flash('Book is not available for rental', 'error')
            return redirect(url_for('books.detail', book_id=book_id))
        
        rental = Rental(
            user_id=user_id,
            book_id=book_id,
            due_date=datetime.utcnow() + timedelta(days=14),
            status='active'
        )
        db.session.add(rental)
        user.add_points(10, 'Book rental')
        db.session.commit()
        
        flash(f'Successfully rented "{book.title}"! Return by {rental.due_date.strftime("%B %d, %Y")}', 'success')
        return redirect(url_for('library.my_library'))
    
    return render_template('rentals/rent.html', book=book)

@rentals_bp.route('/return/<int:rental_id>', methods=['POST'])
def return_book(rental_id):
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    rental = Rental.query.get_or_404(rental_id)
    
    if rental.user_id != user_id:
        flash('Unauthorized', 'error')
        return redirect(url_for('library.my_library'))
    
    if rental.status != 'active':
        flash('This book is already returned', 'error')
        return redirect(url_for('library.my_library'))
    
    rental.returned_at = datetime.utcnow()
    rental.status = 'returned'
    
    user = User.query.get(user_id)
    user.add_points(20, 'Book return')
    
    db.session.commit()
    flash(f'Book returned successfully! You earned 20 points', 'success')
    return redirect(url_for('library.my_library'))

@rentals_bp.route('/my-rentals')
def my_rentals():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    active_rentals = Rental.query.filter_by(user_id=user_id, status='active').all()
    returned_rentals = Rental.query.filter_by(user_id=user_id, status='returned').order_by(Rental.returned_at.desc()).all()
    
    return render_template('rentals/my_rentals.html', 
                         active_rentals=active_rentals,
                         returned_rentals=returned_rentals)
