import os
from flask import Blueprint, render_template, redirect, url_for, request, flash, jsonify, session, current_app
from werkzeug.utils import secure_filename
from flask_login import login_user, logout_user, login_required, current_user
from app.extensions import db
from app.models.user import User
from app.models.story import Story
from app.models.category import Category
from app.models.interaction import Comment, Interaction
from .forms import LoginForm, StoryForm
from .utils import admin_required, save_image

admin_bp = Blueprint('admin', __name__, template_folder='templates')

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('admin.dashboard'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid username or password', 'error')
    return render_template('login.html', form=form)

@admin_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('admin.login'))

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    total_stories = Story.query.count()
    total_categories = Category.query.count()
    total_views = db.session.query(db.func.sum(Story.views)).scalar() or 0
    total_users = User.query.count()
    total_interactions = Interaction.query.count()
    recent_stories = Story.query.order_by(Story.created_at.desc()).limit(5).all()
    return render_template('dashboard.html',
                           total_stories=total_stories,
                           total_categories=total_categories,
                           total_views=total_views,
                           total_users=total_users,
                           total_interactions=total_interactions,
                           recent_stories=recent_stories)

@admin_bp.route('/add-story', methods=['GET', 'POST'])
@login_required
@admin_required
def add_story():
    form = StoryForm()
    form.category_id.choices = [(c.id, f"{c.name_som} / {c.name_eng}") for c in Category.query.all()]
    if form.validate_on_submit():
        # Handle image upload
        image_filename = None
        if form.image.data:
            image_filename = save_image(form.image.data)
        story = Story(
            title_som=form.title_som.data,
            title_eng=form.title_eng.data,
            excerpt_som=form.excerpt_som.data,
            excerpt_eng=form.excerpt_eng.data,
            content_som=form.content_som.data,
            content_eng=form.content_eng.data,
            image=image_filename,
            status=form.status.data,
            category_id=form.category_id.data
        )
        db.session.add(story)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Story added successfully!'})
    return render_template('add_story.html', form=form)

@admin_bp.route('/manage-stories')
@login_required
@admin_required
def manage_stories():
    page = request.args.get('page', 1, type=int)
    stories = Story.query.order_by(Story.created_at.desc()).paginate(page=page, per_page=10)
    categories = Category.query.all()
    return render_template('manage_stories.html', stories=stories, categories=categories)

@admin_bp.route('/edit-story/<int:story_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_story(story_id):
    story = Story.query.get_or_404(story_id)
    form = StoryForm(obj=story)
    form.category_id.choices = [(c.id, f"{c.name_som} / {c.name_eng}") for c in Category.query.all()]
    if form.validate_on_submit():
        story.title_som = form.title_som.data
        story.title_eng = form.title_eng.data
        story.excerpt_som = form.excerpt_som.data
        story.excerpt_eng = form.excerpt_eng.data
        story.content_som = form.content_som.data
        story.content_eng = form.content_eng.data
        story.status = form.status.data
        story.category_id = form.category_id.data
        if form.image.data:
            # Delete old image? optional
            story.image = save_image(form.image.data)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Story updated!'})
    return render_template('edit_story.html', form=form, story=story)

@admin_bp.route('/delete-story/<int:story_id>', methods=['DELETE'])
@login_required
@admin_required
def delete_story(story_id):
    story = Story.query.get_or_404(story_id)
    db.session.delete(story)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Story deleted.'})

@admin_bp.route('/manage-users')
@login_required
@admin_required
def manage_users():
    users = User.query.order_by(User.id.desc()).all()
    return render_template('users.html', users=users)

@admin_bp.route('/interactions')
@login_required
@admin_required
def interactions():
    comments = Comment.query.order_by(Comment.created_at.desc()).all()
    interactions = Interaction.query.order_by(Interaction.created_at.desc()).all()
    return render_template('interactions.html', comments=comments, interactions=interactions)