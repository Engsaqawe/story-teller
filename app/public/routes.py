from flask import Blueprint, render_template, abort, jsonify, request, flash, redirect, url_for
from app.extensions import db
from app.models.story import Story
from app.models.category import Category
from app.models.user import User
from flask_login import login_user, logout_user, current_user, login_required
import random

public_bp = Blueprint('public', __name__, template_folder='templates')

def _get_platform_stats():
    """Helper to fetch platform statistics for the home page."""
    total_users = User.query.count()
    total_views = db.session.query(db.func.sum(Story.views)).scalar() or 0
    total_downloads = db.session.query(db.func.sum(Story.downloads)).scalar() or 0
    total_stories = Story.query.filter_by(status='published').count()
    
    return {
        'users': total_users,
        'views': total_views,
        'downloads': total_downloads,
        'stories': total_stories
    }

@public_bp.route('/')
def home():
    # Fetch all published stories and randomize them
    stories = Story.query.filter_by(status='published').order_by(db.func.random()).all()
    categories = Category.query.all()
    
    # Platform Stats using helper
    stats = _get_platform_stats()
    
    # Latest Comments for "What Visitors Say"
    from app.models.interaction import Comment
    latest_comments = Comment.query.order_by(Comment.created_at.desc()).limit(3).all()
    
    return render_template('home.html', 
                           stories=stories, 
                           categories=categories,
                           stats=stats,
                           latest_comments=latest_comments)

@public_bp.route('/story/<int:story_id>')
def story_detail(story_id):
    story = Story.query.get_or_404(story_id)
    if story.status != 'published':
        abort(404)
    # Increment views
    story.views += 1
    db.session.commit()
    
    # Get the "next" story for swipe navigation
    next_story = Story.query.filter(Story.status == 'published', Story.id > story_id).order_by(Story.id.asc()).first()
    if not next_story:
        next_story = Story.query.filter(Story.status == 'published').order_by(Story.id.asc()).first()
    
    next_id = next_story.id if next_story and next_story.id != story_id else None

    # Get 3 random published stories (excluding current)
    other_stories = Story.query.filter(Story.status=='published', Story.id != story_id).order_by(db.func.random()).limit(3).all()
    return render_template('story_detail.html', story=story, related=other_stories, next_id=next_id)

@public_bp.route('/category/<int:category_id>')
def category_filter(category_id):
    category = Category.query.get_or_404(category_id)
    stories = Story.query.filter_by(category_id=category_id, status='published').order_by(Story.created_at.desc()).all()
    categories = Category.query.all()
    stats = _get_platform_stats()
    return render_template('home.html', stories=stories, current_category=category, categories=categories, stats=stats)

@public_bp.route('/search')
def search():
    query = request.args.get('q', '')
    if query:
        stories = Story.query.filter(
            (Story.title_som.contains(query)) | 
            (Story.title_eng.contains(query)) |
            (Story.content_som.contains(query)) |
            (Story.content_eng.contains(query))
        ).filter_by(status='published').all()
    else:
        stories = []
    
    return render_template('search_results.html', stories=stories, query=query)

@public_bp.route('/random-story')
def random_story():
    # Use a method that works for both SQLite and MySQL
    # Count published stories
    count = Story.query.filter_by(status='published').count()
    if count == 0:
        return jsonify({'error': 'No stories found'}), 404
    
    # Get a random index
    random_idx = random.randint(0, count - 1)
    # Get the story at that index
    story = Story.query.filter_by(status='published').offset(random_idx).first()
    
    return jsonify({'id': story.id})

@public_bp.route('/about')
def about():
    return render_template('about.html')

@public_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('public.home'))
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if User.query.filter_by(username=username).first():
            flash('Username already exists.')
            return redirect(url_for('public.register'))
        if User.query.filter_by(email=email).first():
            flash('Email already registered.')
            return redirect(url_for('public.register'))

        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('public.login'))
    return render_template('register.html')

@public_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('public.home'))
    if request.method == 'POST':
        username_or_email = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter((User.username == username_or_email) | (User.email == username_or_email)).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash(f'Nuugiin wacan, {user.full_name}!', 'success')
            return redirect(url_for('public.home'))
        else:
            flash('Login failed. Check your username/email and password.')
            
    return render_template('login.html')

@public_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Waad ka baxday nidaamka.', 'success')
    return redirect(url_for('public.home'))