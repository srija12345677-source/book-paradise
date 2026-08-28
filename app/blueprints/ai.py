from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify
from app.models.user import User
import os

ai_bp = Blueprint('ai', __name__, url_prefix='/ai')

# Fallback recommendations if API is not available
FALLBACK_RECOMMENDATIONS = [
    {'book': 'The Alchemist', 'reason': 'A philosophical journey about following your dreams'},
    {'book': 'Atomic Habits', 'reason': 'Transform your life through tiny, consistent changes'},
    {'book': 'Sapiens', 'reason': 'A sweeping history of humankind from the Stone Age'},
    {'book': 'The Psychology of Money', 'reason': 'Timeless lessons on wealth and happiness'},
    {'book': 'Ikigai', 'reason': 'Discover your reason for being and find purpose'},
]

@ai_bp.route('/')
def assistant():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    user = User.query.get(user_id)
    return render_template('ai/assistant.html', user=user)

@ai_bp.route('/chat', methods=['POST'])
def chat():
    user_id = session.get('user_id')
    if not user_id:
        return jsonify({'error': 'Not authenticated'}), 401
    
    message = request.json.get('message', '').strip()
    if not message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Fallback recommendation system
    user_message_lower = message.lower()
    
    if any(word in user_message_lower for word in ['recommend', 'suggest', 'book', 'read']):
        # Return a random fallback recommendation
        import random
        rec = random.choice(FALLBACK_RECOMMENDATIONS)
        response = f"I recommend '{rec['book']}'. {rec['reason']}"
    elif any(word in user_message_lower for word in ['hello', 'hi', 'hey']):
        response = "Hello! I'm your personal reading assistant. I can recommend books, discuss reading topics, and help you discover your next favorite book. What would you like to explore?"
    elif any(word in user_message_lower for word in ['fiction', 'mystery', 'romance', 'science']):
        response = "Great choice! I can recommend books in that genre. Would you like me to suggest some bestsellers or hidden gems?"
    else:
        response = "That's an interesting question about books and reading! I'm here to help you discover great books and improve your reading habits."
    
    return jsonify({
        'response': response,
        'is_fallback': True
    })
