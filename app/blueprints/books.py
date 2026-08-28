from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app import db
from app.models.book import Book, Category
from app.models.review import Review
from app.models.favorite import Favorite
from app.models.user import User

books_bp = Blueprint('books', __name__, url_prefix='/books')

@books_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    category_id = request.args.get('category', type=int)
    search_query = request.args.get('search', '')
    sort_by = request.args.get('sort', 'rating')
    
    query = Book.query
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    if search_query:
        query = query.filter(
            (Book.title.ilike(f'%{search_query}%')) |
            (Book.author.ilike(f'%{search_query}%'))
        )
    
    if sort_by == 'rating':
        query = query.order_by(Book.rating.desc())
    elif sort_by == 'price_low':
        query = query.order_by(Book.price.asc())
    elif sort_by == 'price_high':
        query = query.order_by(Book.price.desc())
    elif sort_by == 'newest':
        query = query.order_by(Book.created_at.desc())
    
    books = query.paginate(page=page, per_page=12)
    categories = Category.query.all()
    
    return render_template('books/index.html', books=books, categories=categories, 
                         category_id=category_id, search_query=search_query, sort_by=sort_by)

@books_bp.route('/<int:book_id>')
def detail(book_id):
    book = Book.query.get_or_404(book_id)
    reviews = Review.query.filter_by(book_id=book_id).all()
    user_id = session.get('user_id')
    is_favorite = False
    user_review = None
    
    if user_id:
        is_favorite = Favorite.query.filter_by(user_id=user_id, book_id=book_id).first() is not None
        user_review = Review.query.filter_by(user_id=user_id, book_id=book_id).first()
    
    return render_template('books/detail.html', book=book, reviews=reviews, 
                         is_favorite=is_favorite, user_review=user_review)

@books_bp.route('/<int:book_id>/review', methods=['POST'])
def add_review(book_id):
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in to review', 'error')
        return redirect(url_for('auth.login'))
    
    book = Book.query.get_or_404(book_id)
    rating = request.form.get('rating', type=int)
    review_text = request.form.get('review_text', '')
    
    if not rating or rating < 1 or rating > 5:
        flash('Invalid rating', 'error')
        return redirect(url_for('books.detail', book_id=book_id))
    
    # Check if user already reviewed
    existing_review = Review.query.filter_by(user_id=user_id, book_id=book_id).first()
    if existing_review:
        existing_review.rating = rating
        existing_review.review_text = review_text
    else:
        review = Review(user_id=user_id, book_id=book_id, rating=rating, review_text=review_text)
        db.session.add(review)
    
    db.session.commit()
    flash('Review submitted successfully!', 'success')
    return redirect(url_for('books.detail', book_id=book_id))

@books_bp.route('/<int:book_id>/favorite', methods=['POST'])
def toggle_favorite(book_id):
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    book = Book.query.get_or_404(book_id)
    favorite = Favorite.query.filter_by(user_id=user_id, book_id=book_id).first()
    
    if favorite:
        db.session.delete(favorite)
        flash('Removed from favorites', 'success')
    else:
        new_favorite = Favorite(user_id=user_id, book_id=book_id)
        db.session.add(new_favorite)
        flash('Added to favorites', 'success')
    
    db.session.commit()
    return redirect(url_for('books.detail', book_id=book_id))
