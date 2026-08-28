from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from app import db
from app.models.game_score import GameScore
from app.models.user import User
import random
import json

games_bp = Blueprint('games', __name__, url_prefix='/games')

@games_bp.route('/')
def index():
    return render_template('games/index.html')

@games_bp.route('/quiz')
def quiz():
    return render_template('games/quiz.html')

@games_bp.route('/quiz/submit', methods=['POST'])
def submit_quiz():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    score = request.json.get('score', 0)
    
    game_score = GameScore(user_id=user_id, game_name='Quiz', score=score)
    db.session.add(game_score)
    
    user = User.query.get(user_id)
    points_earned = int(score / 2)  # 1 point per 2% score
    user.add_points(points_earned, f'Quiz game - Score: {score}')
    
    db.session.commit()
    
    return {'success': True, 'points_earned': points_earned}

@games_bp.route('/rapid-fire')
def rapid_fire():
    return render_template('games/rapid_fire.html')

@games_bp.route('/rapid-fire/submit', methods=['POST'])
def submit_rapid_fire():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    score = request.json.get('score', 0)
    
    game_score = GameScore(user_id=user_id, game_name='Rapid Fire', score=score)
    db.session.add(game_score)
    
    user = User.query.get(user_id)
    points_earned = int(score / 5)  # 1 point per 5% score
    user.add_points(points_earned, f'Rapid Fire game - Score: {score}')
    
    db.session.commit()
    
    return {'success': True, 'points_earned': points_earned}

@games_bp.route('/memory-match')
def memory_match():
    return render_template('games/memory_match.html')

@games_bp.route('/memory-match/submit', methods=['POST'])
def submit_memory_match():
    user_id = session.get('user_id')
    if not user_id:
        flash('You must be logged in', 'error')
        return redirect(url_for('auth.login'))
    
    score = request.json.get('score', 0)
    moves = request.json.get('moves', 0)
    
    game_score = GameScore(user_id=user_id, game_name='Memory Match', score=score)
    db.session.add(game_score)
    
    user = User.query.get(user_id)
    points_earned = max(30 - moves, 10)  # More points for fewer moves
    user.add_points(points_earned, f'Memory Match game - Moves: {moves}')
    
    db.session.commit()
    
    return {'success': True, 'points_earned': points_earned}

@games_bp.route('/leaderboard')
def leaderboard():
    top_players = db.session.query(User).order_by(User.points.desc()).limit(10).all()
    return render_template('games/leaderboard.html', top_players=top_players)
