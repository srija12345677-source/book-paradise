from app import db
from app.models.user import User
from app.models.book import Book, Category
from datetime import datetime

BOOK_COVERS = {
    'To Kill a Mockingbird': 'https://images.unsplash.com/photo-1495446815901-a7297e8b7f3d?w=300&h=400&fit=crop',
    'Sapiens': 'https://images.unsplash.com/photo-1507842217343-583f20270319?w=300&h=400&fit=crop',
    'The Alchemist': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=300&h=400&fit=crop',
    'The Psychology of Money': 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=300&h=400&fit=crop',
    'Ikigai': 'https://images.unsplash.com/photo-1507842217343-583f20270319?w=300&h=400&fit=crop',
    'Atomic Habits': 'https://images.unsplash.com/photo-1516979187457-635ffe35ff81?w=300&h=400&fit=crop',
    'Rich Dad Poor Dad': 'https://images.unsplash.com/photo-1491841573634-28fb1d3a814d?w=300&h=400&fit=crop',
    'Think and Grow Rich': 'https://images.unsplash.com/photo-1507842217343-583f20270319?w=300&h=400&fit=crop',
    'The Hobbit': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=300&h=400&fit=crop',
    '1984': 'https://images.unsplash.com/photo-1495446815901-a7297e8b7f3d?w=300&h=400&fit=crop',
    'Pride and Prejudice': 'https://images.unsplash.com/photo-1507842217343-583f20270319?w=300&h=400&fit=crop',
    'The Book Thief': 'https://images.unsplash.com/photo-1516979187457-635ffe35ff81?w=300&h=400&fit=crop'
}

BOOKS_DATA = [
    {'title': 'To Kill a Mockingbird', 'author': 'Harper Lee', 'category': 'Fiction', 'price': 12.99, 'rating': 4.8, 'description': 'A gripping tale of racial injustice and childhood innocence in the American South.'},
    {'title': 'Sapiens', 'author': 'Yuval Noah Harari', 'category': 'Science', 'price': 18.99, 'rating': 4.7, 'description': 'From the Stone Age to modern times, a sweeping history of humankind.'},
    {'title': 'The Alchemist', 'author': 'Paulo Coelho', 'category': 'Fiction', 'price': 14.99, 'rating': 4.6, 'description': 'A philosophical novel about following your dreams and listening to your heart.'},
    {'title': 'The Psychology of Money', 'author': 'Morgan Housel', 'category': 'Finance', 'price': 16.99, 'rating': 4.7, 'description': 'Timeless lessons on wealth, greed, and happiness.'},
    {'title': 'Ikigai', 'author': 'Héctor García', 'category': 'Self Help', 'price': 15.99, 'rating': 4.5, 'description': 'Discover your reason for being with the Japanese concept of ikigai.'},
    {'title': 'Atomic Habits', 'author': 'James Clear', 'category': 'Self Help', 'price': 17.99, 'rating': 4.7, 'description': 'Transform your life through tiny, consistent changes.'},
    {'title': 'Rich Dad Poor Dad', 'author': 'Robert T. Kiyosaki', 'category': 'Finance', 'price': 16.99, 'rating': 4.6, 'description': 'Lessons on money and investing from two very different fathers.'},
    {'title': 'Think and Grow Rich', 'author': 'Napoleon Hill', 'category': 'Finance', 'price': 14.99, 'rating': 4.5, 'description': 'The classic guide to achieving success and financial freedom.'},
    {'title': 'The Hobbit', 'author': 'J.R.R. Tolkien', 'category': 'Fiction', 'price': 13.99, 'rating': 4.8, 'description': 'An unexpected journey into Middle Earth filled with adventure and wonder.'},
    {'title': '1984', 'author': 'George Orwell', 'category': 'Fiction', 'price': 12.99, 'rating': 4.6, 'description': 'A dystopian masterpiece exploring themes of power, control, and freedom.'},
    {'title': 'Pride and Prejudice', 'author': 'Jane Austen', 'category': 'Romance', 'price': 11.99, 'rating': 4.7, 'description': 'A timeless romance of misunderstandings, growth, and true love.'},
    {'title': 'The Book Thief', 'author': 'Markus Zusak', 'category': 'Fiction', 'price': 15.99, 'rating': 4.7, 'description': 'A stunning story set in Nazi Germany, narrated by Death himself.'}
]

def seed_data():
    # Clear existing data
    db.session.query(Book).delete()
    db.session.query(Category).delete()
    db.session.query(User).delete()
    db.session.commit()
    
    # Create categories
    categories_list = ['Fiction', 'Mystery', 'Romance', 'Science', 'Self Help', 'Finance', 'Biography', 'History', 'Technology', 'Education']
    categories = {}
    for cat_name in categories_list:
        cat = Category(name=cat_name)
        db.session.add(cat)
        categories[cat_name] = cat
    db.session.commit()
    
    # Create books
    for book_data in BOOKS_DATA:
        book = Book(
            title=book_data['title'],
            author=book_data['author'],
            category=categories[book_data['category']],
            price=book_data['price'],
            rating=book_data['rating'],
            description=book_data['description'],
            cover_image=BOOK_COVERS.get(book_data['title'], 'https://via.placeholder.com/300x400?text=Book+Cover'),
            available=True,
            review_count=int(book_data['rating'] * 20)
        )
        db.session.add(book)
    db.session.commit()
    
    # Create test user
    test_user = User(username='testuser', email='test@example.com', bio='A passionate reader')
    test_user.set_password('password123')
    db.session.add(test_user)
    db.session.commit()
    
    print('✅ Database seeded successfully!')
