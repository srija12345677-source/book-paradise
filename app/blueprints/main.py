from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from app import db
from app.models.book import Book, Category
from app.models.study_booking import StudyBooking
from app.models.user import User
from datetime import datetime, timedelta

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    # Get recommended books
    recommended_books = Book.query.order_by(Book.rating.desc()).limit(6).all()
    categories = Category.query.all()
    
    return render_template('index.html', 
                         recommended_books=recommended_books,
                         categories=categories)

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/study-in-library')
def study_in_library():
    user_id = session.get('user_id')
    user_bookings = []
    
    if user_id:
        user_bookings = StudyBooking.query.filter_by(user_id=user_id, status='confirmed').all()
    
    # Available time slots
    time_slots = [
        '09:00-11:00',
        '11:00-13:00',
        '13:00-15:00',
        '15:00-17:00',
        '17:00-19:00',
        '19:00-21:00'
    ]
    
    # Available seats
    seats = [f'{chr(65+i)}{j+1}' for i in range(5) for j in range(5)]  # A1-E5
    
    return render_template('study_in_library.html', 
                         time_slots=time_slots,
                         seats=seats,
                         user_bookings=user_bookings)

@main_bp.route('/study-booking', methods=['POST'])
def book_study_seat():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    date_str = request.form.get('date')
    time_slot = request.form.get('time_slot')
    seat = request.form.get('seat')
    
    try:
        booking_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except:
        flash('Invalid date', 'error')
        return redirect(url_for('main.study_in_library'))
    
    # Check if seat is already booked
    existing = StudyBooking.query.filter_by(
        date=booking_date,
        time_slot=time_slot,
        seat=seat,
        status='confirmed'
    ).first()
    
    if existing:
        flash('This seat is already booked for that time', 'error')
        return redirect(url_for('main.study_in_library'))
    
    booking = StudyBooking(
        user_id=user_id,
        date=booking_date,
        time_slot=time_slot,
        seat=seat,
        status='confirmed'
    )
    db.session.add(booking)
    
    user = User.query.get(user_id)
    user.add_points(5, 'Study library booking')
    
    db.session.commit()
    flash(f'Successfully booked seat {seat} for {time_slot} on {booking_date}!', 'success')
    return redirect(url_for('main.study_in_library'))

@main_bp.route('/home-delivery')
def home_delivery():
    return render_template('home_delivery.html')

@main_bp.route('/home-delivery/submit', methods=['POST'])
def submit_delivery():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    name = request.form.get('name')
    phone = request.form.get('phone')
    address = request.form.get('address')
    book_id = request.form.get('book_id')
    
    if not all([name, phone, address, book_id]):
        flash('All fields are required', 'error')
        return redirect(url_for('main.home_delivery'))
    
    # In a real app, save this to database
    flash('Delivery request submitted successfully! Our team will contact you soon.', 'success')
    return redirect(url_for('main.home_delivery'))
