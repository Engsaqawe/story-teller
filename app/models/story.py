from app.extensions import db
from datetime import datetime

class Story(db.Model):
    __tablename__ = 'stories'

    id = db.Column(db.Integer, primary_key=True)
    title_som = db.Column(db.String(200), nullable=False)
    title_eng = db.Column(db.String(200), nullable=False)
    excerpt_som = db.Column(db.Text)
    excerpt_eng = db.Column(db.Text)
    content_som = db.Column(db.Text, nullable=False)
    content_eng = db.Column(db.Text, nullable=False)
    image = db.Column(db.String(300))  # filename or URL
    status = db.Column(db.String(20), default='draft')  # draft / published
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    views = db.Column(db.Integer, default=0)
    downloads = db.Column(db.Integer, default=0)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=True)

    def __repr__(self):
        return f'<Story {self.title_eng}>'