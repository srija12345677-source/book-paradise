from flask import Blueprint, render_template, session, redirect, url_for, flash
from app import db
from app.models.user import User
from app.models.reward import Reward

rewards_bp = Blueprint('rewards', __name__, url_prefix='/rewards')

@rewards_bp.route('/')
def index():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    user = User.query.get_or_404(user_id)
    rewards_history = Reward.query.filter_by(user_id=user_id).order_by(Reward.created_at.desc()).all()
    
    # Calculate achievements
    achievements = []
    if user.points >= 50:
        achievements.append({'name': 'Book Lover', 'icon': '📚', 'description': 'Earned 50 points'})
    if user.points >= 100:
        achievements.append({'name': 'Reading Champion', 'icon': '🏆', 'description': 'Earned 100 points'})
    if user.points >= 200:
        achievements.append({'name': 'Library Legend', 'icon': '👑', 'description': 'Earned 200 points'})
    
    return render_template('rewards/index.html',
                         user=user,
                         rewards_history=rewards_history,
                         achievements=achievements)
