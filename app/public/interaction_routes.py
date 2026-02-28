from flask import Blueprint, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from app.extensions import db
from app.models.interaction import Interaction, Comment
from app.models.story import Story

interaction_bp = Blueprint('interaction', __name__)

@interaction_bp.route('/like/<int:story_id>', methods=['POST'])
@login_required
def like_story(story_id):
    story = Story.query.get_or_404(story_id)
    existing = Interaction.query.filter_by(user_id=current_user.id, story_id=story_id).first()
    
    if existing:
        if not existing.is_dislike:
            # Already liked, so unlike
            db.session.delete(existing)
            message = "Like removed"
            liked = False
        else:
            # Change dislike to like
            existing.is_dislike = False
            message = "Changed to Like"
            liked = True
    else:
        # New like
        interaction = Interaction(user_id=current_user.id, story_id=story_id, is_dislike=False)
        db.session.add(interaction)
        message = "Story liked"
        liked = True
    
    db.session.commit()
    
    # Calculate counts
    likes = Interaction.query.filter_by(story_id=story_id, is_dislike=False).count()
    dislikes = Interaction.query.filter_by(story_id=story_id, is_dislike=True).count()
    
    return jsonify({
        'success': True, 
        'message': message, 
        'liked': liked,
        'likes_count': likes,
        'dislikes_count': dislikes
    })

@interaction_bp.route('/dislike/<int:story_id>', methods=['POST'])
@login_required
def dislike_story(story_id):
    story = Story.query.get_or_404(story_id)
    existing = Interaction.query.filter_by(user_id=current_user.id, story_id=story_id).first()
    
    if existing:
        if existing.is_dislike:
            # Already disliked, so remove
            db.session.delete(existing)
            message = "Dislike removed"
            disliked = False
        else:
            # Change like to dislike
            existing.is_dislike = True
            message = "Changed to Dislike"
            disliked = True
    else:
        # New dislike
        interaction = Interaction(user_id=current_user.id, story_id=story_id, is_dislike=True)
        db.session.add(interaction)
        message = "Story disliked"
        disliked = True
    
    db.session.commit()
    
    # Calculate counts
    likes = Interaction.query.filter_by(story_id=story_id, is_dislike=False).count()
    dislikes = Interaction.query.filter_by(story_id=story_id, is_dislike=True).count()
    
    return jsonify({
        'success': True, 
        'message': message, 
        'disliked': disliked,
        'likes_count': likes,
        'dislikes_count': dislikes
    })

@interaction_bp.route('/comment/<int:story_id>', methods=['POST'])
@login_required
def add_comment(story_id):
    content = request.form.get('content')
    if not content:
        flash('Comment cannot be empty.')
        return redirect(url_for('public.story_detail', story_id=story_id))
    
    comment = Comment(content=content, user_id=current_user.id, story_id=story_id)
    db.session.add(comment)
    db.session.commit()
    
    flash('Comment added successfully!', 'success')
    return redirect(url_for('public.story_detail', story_id=story_id))

@interaction_bp.route('/download-track/<int:story_id>', methods=['POST'])
def download_track(story_id):
    story = Story.query.get_or_404(story_id)
    story.downloads += 1
    db.session.commit()
    return jsonify({'success': True, 'downloads': story.downloads})
