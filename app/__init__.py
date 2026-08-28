from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///book_paradise.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize database
    db.init_app(app)
    
    # Register blueprints
    from app.blueprints.main import main_bp
    from app.blueprints.auth import auth_bp
    from app.blueprints.books import books_bp
    from app.blueprints.rentals import rentals_bp
    from app.blueprints.library import library_bp
    from app.blueprints.rewards import rewards_bp
    from app.blueprints.games import games_bp
    from app.blueprints.ai import ai_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(rentals_bp)
    app.register_blueprint(library_bp)
    app.register_blueprint(rewards_bp)
    app.register_blueprint(games_bp)
    app.register_blueprint(ai_bp)
    
    # Error handlers
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('errors/404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(e):
        return render_template('errors/500.html'), 500
    
    # Context processor for user in templates
    @app.context_processor
    def inject_user():
        from flask import session
        user = None
        if 'user_id' in session:
            from app.models.user import User
            user = User.query.get(session.get('user_id'))
        return dict(current_user=user)
    
    return app
