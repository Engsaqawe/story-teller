from app.extensions import db

class Category(db.Model):
    __tablename__ = 'categories'

    id = db.Column(db.Integer, primary_key=True)
    name_som = db.Column(db.String(50), unique=True, nullable=False)
    name_eng = db.Column(db.String(50), unique=True, nullable=False)
    stories = db.relationship('Story', backref='category', lazy=True)

    def __repr__(self):
        return f'<Category {self.name}>'