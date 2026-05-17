import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
django.setup()

from website.models import CareerCategory, CareerArticle, CareerExpert
from website.career_advice_data import get_career_advice_data, create_slug

def populate_db():
    print("Starting database population...")
    data = get_career_advice_data()
    
    # Create Experts first
    experts_map = {}
    experts_info = [
        {
            'name': 'Waqar A.',
            'title': 'Senior Career Strategist',
            'specialty': 'Federal Employment Specialist',
            'bio': '15+ years helping professionals navigate federal hiring processes. Former HR director at Department of Defense with insider knowledge of USAJOBS optimization.',
            'image': 'https://images.unsplash.com/photo-1732507463052-14dbc60899ee',
            'tags': ['USAJOBS Expert', 'Security Clearance']
        },
        {
            'name': 'Tazeen F.',
            'title': 'Executive Coach',
            'specialty': 'Corporate Strategy Specialist',
            'bio': 'Former Fortune 500 executive with 20+ years in corporate leadership. Specializes in C-suite positioning and executive-level career advancement strategies.',
            'image': 'https://images.unsplash.com/photo-1662104935786-d2cb6ce587d8',
            'tags': ['Executive Level', 'Salary Expert']
        },
        {
            'name': 'Tazeen F.',
            'title': 'Transition Specialist',
            'specialty': 'Military & Federal Expert',
            'bio': 'Retired military officer with expertise in career transitions. Helps veterans and federal employees successfully navigate to civilian opportunities.',
            'image': 'https://images.unsplash.com/photo-1713973573211-7f282ce309ad',
            'tags': ['Military Transition', 'Federal Expert']
        }
    ]
    
    for info in experts_info:
        expert, created = CareerExpert.objects.get_or_create(
            name=info['name'],
            defaults={
                'title': info['title'],
                'specialty': info['specialty'],
                'bio': info['bio'],
                'tags': info['tags']
            }
        )
        # Note: Handling image requires downloading or just keeping as URL if we hack it, 
        # but Expert.image is an ImageField. For now, we'll manually set a URL string which Django 
        # might allow if the field isn't strictly validated on save.
        experts_map[info['name']] = expert
        if created:
            print(f"Created expert: {expert.name}")
    
    # Categories
    for cat_data in data['categories']:
        category, created = CareerCategory.objects.get_or_create(
            slug=cat_data['slug'],
            defaults={
                'name': cat_data['name'],
                'description': cat_data['description'],
                'is_active': True
            }
        )
        if created:
            print(f"Created category: {category.name}")
        else:
            print(f"Category already exists: {category.name}")
            
        # Articles in this category
        for art_data in cat_data['articles']:
            article, created = CareerArticle.objects.get_or_create(
                slug=art_data['slug'],
                defaults={
                    'category': category,
                    'expert': experts_map.get(art_data['author']),
                    'title': art_data['title'],
                    'excerpt': art_data['excerpt'],
                    'content': "Full article content for " + art_data['title'] + " can be edited in admin.",
                    'image': art_data['image'],
                    'author': art_data['author'],
                    'read_time': art_data['read_time'],
                    'is_published': True
                }
            )
            if not created:
                article.expert = experts_map.get(art_data['author'])
                article.save()
            print(f"Processed article: {article.title}")

    # Handle featured articles (mark them as featured in DB)
    for feat_art in data['featured_articles']:
        # Get or create the category for the featured article
        feat_category, _ = CareerCategory.objects.get_or_create(
            name=feat_art['category'],
            defaults={'slug': create_slug(feat_art['category']), 'is_active': True}
        )
        article, created = CareerArticle.objects.get_or_create(
            slug=feat_art['slug'],
            defaults={
                'category': feat_category,
                'expert': experts_map.get(feat_art['author']),
                'title': feat_art['title'],
                'excerpt': feat_art['excerpt'],
                'content': "Full article content for " + feat_art['title'] + " can be edited in admin.",
                'image': feat_art['image'],
                'author': feat_art['author'],
                'author_title': feat_art.get('author_title', 'Career Specialist'),
                'author_image': feat_art.get('author_image', ''),
                'read_time': "5 min read",
                'is_published': True,
                'is_featured': True,
                'bg_gradient': feat_art.get('bg_gradient', 'from-primary-50 to-secondary-100'),
                'category_class': feat_art.get('category_class', 'bg-primary text-white'),
                'btn_class': feat_art.get('btn_class', 'btn-primary')
            }
        )
        if not created:
            article.is_featured = True
            article.expert = experts_map.get(feat_art['author'])
            article.author_title = feat_art.get('author_title', article.author_title)
            article.author_image = feat_art.get('author_image', article.author_image)
            article.bg_gradient = feat_art.get('bg_gradient', article.bg_gradient)
            article.category_class = feat_art.get('category_class', article.category_class)
            article.btn_class = feat_art.get('btn_class', article.btn_class)
            article.save()
            print(f"Updated featured article: {article.title}")
        else:
            print(f"Created featured article: {article.title}")

    print("Population complete!")

if __name__ == "__main__":
    populate_db()
