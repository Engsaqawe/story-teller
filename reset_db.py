from app import create_app
from app.extensions import db
from app.models.category import Category
from app.models.story import Story
from app.models.user import User
from app.models.interaction import Comment, Interaction
from werkzeug.security import generate_password_hash
import sqlalchemy as sa

app = create_app()
with app.app_context():
    print("Dropping all tables...")
    db.drop_all()
    print("Recreating all tables...")
    db.create_all()
    
    # Create Admin User
    admin = User(
        username='admin', 
        email='admin@sheekeeye.com', 
        full_name='System Admin', 
        is_admin=True
    )
    admin.set_password('admin123')
    db.session.add(admin)
    
    # Seed Categories
    print("Seeding categories...")
    cats = [
        {"som": "Jacayl", "eng": "Love"},
        {"som": "Waxbarasho", "eng": "Education"},
        {"som": "Halyeeyo", "eng": "Legendary"},
        {"som": "Qosol", "eng": "Funny"},
        {"som": "Mushkilad", "eng": "Dilemma"}
    ]
    
    cat_objs = {}
    for c in cats:
        cat = Category(name_som=c['som'], name_eng=c['eng'])
        db.session.add(cat)
        db.session.flush() # To get IDs
        cat_objs[c['eng']] = cat
    
    # Seed some initial stories to make it look "alive"
    print("Seeding initial stories...")
    stories_data = [
        {
            "title_som": "Qorrax Soo Bixii",
            "title_eng": "The Sunrise",
            "content_som": "Rajo cusub subax kasta waa bilowga nolol qurux badan. Markii qorraxdu soo baxdo, waxay keentaa iftiin iyo diirimaad qalbiga geliya raynrayn.",
            "content_eng": "A new hope every morning is the beginning of a beautiful life. When the sun rises, it brings light and warmth that fills the heart with joy.",
            "cat": "Legendary",
            "img": "https://images.unsplash.com/photo-1470252641388-e2608c48ceba?w=800&auto=format"
        },
        {
            "title_som": "Sheeko 2",
            "title_eng": "Story 2",
            "content_som": "Qoraalkan waa mid xiiso leh oo ka hadlaya dhacdooyin layaab leh oo ku saabsan nolosha reer miyiga.",
            "content_eng": "This text is interesting and speaks about amazing events regarding rural life.",
            "cat": "Funny",
            "img": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800&auto=format"
        },
        {
            "title_som": "Wiilkii iyo Libaaxa",
            "title_eng": "The Boy and the Lion",
            "content_som": "Maalin maalmaha ka mid ah, wiil yar ayaa ku dhex lumay kayn weyn. Wuxuu la kulmay libaax xoog badan oo dhaawac ah.",
            "content_eng": "One day, a young boy got lost in a large forest. He met a powerful lion that was injured.",
            "cat": "Education",
            "img": "https://images.unsplash.com/photo-1564349683136-77e08bef1ef1?w=800&auto=format"
        }
    ]
    
    for s in stories_data:
        story = Story(
            title_som=s['title_som'],
            title_eng=s['title_eng'],
            content_som=s['content_som'],
            content_eng=s['content_eng'],
            status='published',
            category_id=cat_objs[s['cat']].id,
            image=s['img']
        )
        db.session.add(story)
        
    db.session.commit()
    print("Database reset and seeded successfully.")
