import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
django.setup()
from website.models import ServiceCategory, ServicePackage

cat = ServiceCategory.objects.filter(slug='add-ons').first()
if cat:
    pkgs = ServicePackage.objects.filter(category=cat)
    print(f'Category: {cat.name}, Packages: {pkgs.count()}')
    for p in pkgs:
        print(f'  - {p.name}: ${p.price}')
else:
    print('add-ons category NOT found in database!')
    print('All categories:')
    for c in ServiceCategory.objects.all():
        print(f'  - {c.slug}: {c.name}')
