# Book Paradise

**Your Reading Paradise Awaits**

A modern reading ecosystem combining:
- Online Bookstore
- Book Rental Platform
- Personal Library Management
- Study in Library Booking
- Home Delivery Service
- Rewards System
- Reading Games
- AI Reading Assistant

## Features

✨ Browse and rent books
🏫 Book study seats in library
📚 Manage your personal library
🎮 Play reading games
🤖 Get AI book recommendations
🏆 Earn rewards points
💬 Write and read reviews

## Tech Stack

**Backend:**
- Python
- Flask
- SQLAlchemy ORM
- SQLite Database

**Frontend:**
- HTML5
- CSS3
- Vanilla JavaScript
- Responsive Design

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/book-paradise.git
cd book-paradise
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
```

5. Initialize the database:
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
...     from app.seeds import seed_data
...     seed_data()
>>> exit()
```

6. Run the application:
```bash
python run.py
```

Access the application at `http://localhost:5000`

## Project Structure

```
book-paradise/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── book.py
│   │   ├── rental.py
│   │   └── ...
│   ├── blueprints/
│   │   ├── main.py
│   │   ├── auth.py
│   │   ├── books.py
│   │   ├── rentals.py
│   │   ├── library.py
│   │   ├── rewards.py
│   │   ├── games.py
│   │   ├── ai.py
│   │   └── ...
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   └── images/
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── auth/
│   │   ├── books/
│   │   └── ...
│   └── seeds.py
├── run.py
├── requirements.txt
└── README.md
```

## License

MIT License - Made with ❤️
