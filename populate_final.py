from app import create_app
from app.extensions import db
from app.models.story import Story
from app.models.category import Category

app = create_app()
with app.app_context():
    # Ensure a category exists
    cat = Category.query.first()
    if not cat:
        cat = Category(name='General')
        db.session.add(cat)
        db.session.commit()
    
    # Update existing stories if any
    existing_stories = Story.query.all()
    placeholders = [
        "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=800&auto=format",
        "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800&auto=format",
        "https://images.unsplash.com/photo-1474933162741-31f47d4e5429?w=800&auto=format",
        "https://images.unsplash.com/photo-1516979187457-637abb4f9353?w=800&auto=format",
        "https://images.unsplash.com/photo-1519791883288-dc8bd696e667?w=800&auto=format",
        "https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8?w=800&auto=format"
    ]
    
    for i, s in enumerate(existing_stories):
        s.status = 'published'
        s.image = placeholders[i % len(placeholders)]
    
    # Add 10 more stories
    new_stories_data = [
        ("Sheekada Libaaxa", "The Lion's Tale", "Sheeko ku saabsan awoodda iyo xilka.", "A story about power and responsibility.", "Dhaqankii hore ee Soomaaliyeed...", "In ancient Somali culture...", "https://images.unsplash.com/photo-1546182990-dffeafbe841d?w=800&auto=format"),
        ("Geel Jire", "The Camel Herder", "Safarkii dheeraa ee saxaraha.", "The long journey across the desert.", "Maalin kasta wuxuu la socday kurtiisa...", "Every day he followed his herd...", "https://images.unsplash.com/photo-1557124816-e9b7d5d4bda2?w=800&auto=format"),
        ("Badda iyo Nabadda", "The Sea and Peace", "Xikmadda hirarka badda.", "The wisdom of the ocean waves.", "Badda waa hanti aan dhammaan...", "The sea is an endless treasure...", "https://images.unsplash.com/photo-1505118380757-91f5f45d8de0?w=800&auto=format"),
        ("Hiddaha iyo Dhaqanka", "Culture and Heritage", "Ilayska mustaqbalka.", "The light of the future.", "Dhaqanku waa aqoonsiga qofka...", "Culture is one's identity...", "https://images.unsplash.com/photo-1523438885200-e635ba2c371e?w=800&auto=format"),
        ("Xiddigaha", "The Stars", "Hagaha socotada habeenkii.", "The guide for night travelers.", "Habeenkii xiddiguhu waxay noo sheegaan sheekooyin...", "At night, the stars tell us stories...", "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=800&auto=format"),
        ("Buuraha Dhaadheer", "The High Mountains", "Awoodda dabeecadda.", "The power of nature.", "Buuraha waxay u muuqdaan kuwo aamusan balse...", "The mountains seem silent but...", "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800&auto=format"),
        ("Webiga Jubba", "The Juba River", "Noloshii hareeraha webiga.", "Life by the river side.", "Webigu wuxuu keenaa barako iyo nolol...", "The river brings blessings and life...", "https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=800&auto=format"),
        ("Gabayadii Hore", "Ancient Poems", "Codka awoowayaasheen.", "The voice of our ancestors.", "Gabaygu waa hubka ugu weyn...", "Poetry is the greatest weapon...", "https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800&auto=format"),
        ("Qorrax Soo Bixii", "The Sunrise", "Rajo cusub subax kasta.", "A new hope every morning.", "Markay qorraxdu soo baxdo...", "When the sun rises...", "https://images.unsplash.com/photo-1470252641388-e2608c48ceba?w=800&auto=format"),
        ("Nabadda Gobolka", "Regional Peace", "Wada noolaanshaha bulshada.", "Community coexistence.", "Nabadda waa aasaaska nolosha...", "Peace is the foundation of life...", "https://images.unsplash.com/photo-1511632765486-a01980e01a18?w=800&auto=format")
    ]
    
    for title_som, title_eng, exc_som, exc_eng, cont_som, cont_eng, img in new_stories_data:
        story = Story(
            title_som=title_som,
            title_eng=title_eng,
            excerpt_som=exc_som,
            excerpt_eng=exc_eng,
            content_som=cont_som,
            content_eng=cont_eng,
            status='published',
            image=img,
            category_id=cat.id
        )
        db.session.add(story)
    
    db.session.commit()
    print("Updated existing stories and added 10 new ones.")
