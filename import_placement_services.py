
import os
import django
import sys

# Set up Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
django.setup()

from website.models import ServiceCategory, ServicePackage, PackageFeature

PLACEMENT_SERVICES_DATA = {
    'federal-market-placement': {
        'name': 'Federal Market Placement',
        'description': 'Navigate the complex federal hiring process with insider knowledge and strategic positioning for USAJOBS success.',
        'price': 2497, # Placeholder price, can be edited in admin
        'icon': '<svg class="w-8 h-8 text-primary" fill="currentColor" viewBox="0 0 20 20"><path d="M10 2L3 7v11h4v-6h6v6h4V7l-7-5z" /></svg>',
        'metric_label': 'Success Rate',
        'metric_value': '92%',
        'metric_subtext': 'Federal placement success',
        'metric_bg': 'bg-primary-50',
        'metric_text': 'text-primary-900',
        'features': [
            'USAJOBS application optimization and strategic targeting',
            'Security clearance guidance and timeline management',
            'Federal interview preparation and panel coaching',
            'Grade level positioning and salary negotiation'
        ]
    },
    'civilian-market-placement': {
        'name': 'Civilian Market Placement',
        'description': 'Strategic positioning in the private sector with executive-level coaching and corporate market intelligence.',
        'price': 2497,
        'icon': '<svg class="w-8 h-8 text-accent" fill="currentColor" viewBox="0 0 20 20"><path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3z" /></svg>',
        'metric_label': 'Average Increase',
        'metric_value': '$28K',
        'metric_subtext': 'Civilian salary boost',
        'metric_bg': 'bg-accent-50',
        'metric_text': 'text-accent-900',
        'features': [
            'Executive search and hidden job market access',
            'LinkedIn optimization and professional branding',
            'Corporate interview strategies and case studies',
            'Salary benchmarking and negotiation mastery'
        ]
    },
    'dual-track-strategy': {
        'name': 'Dual-Track Strategy',
        'description': 'Maximize opportunities by pursuing both markets simultaneously with coordinated strategies and timeline management.',
        'price': 4997,
        'icon': '<svg class="w-8 h-8 text-secondary-700" fill="currentColor" viewBox="0 0 20 20"><path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>',
        'metric_label': 'Success Multiplier',
        'metric_value': '2.4x',
        'metric_subtext': 'More opportunities',
        'metric_bg': 'bg-secondary-50',
        'metric_text': 'text-secondary-900',
        'features': [
            'Coordinated application timing and strategy',
            'Cross-sector skill translation and positioning',
            'Multiple offer negotiation and decision support',
            'Long-term career trajectory planning'
        ]
    }
}

def import_placement_services():
    # Create or get the category
    category, created = ServiceCategory.objects.get_or_create(
        slug='job-placement-services',
        defaults={
            'name': 'Job Placement Services',
            'description': 'Comprehensive job placement support for federal and civilian sectors.',
            'order': 10 # Put it towards the end or where appropriate
        }
    )
    if not created:
        print(f"Category '{category.name}' already exists.")

    for slug, data in PLACEMENT_SERVICES_DATA.items():
        package, p_created = ServicePackage.objects.update_or_create(
            slug=slug,
            defaults={
                'category': category,
                'name': data['name'],
                'description': data['description'],
                'price': data['price'],
                'icon_svg': data['icon'],
                'success_metric_label': data['metric_label'],
                'success_metric_value': data['metric_value'],
                'success_metric_subtext': data['metric_subtext'],
                'metric_bg_class': data['metric_bg'],
                'metric_text_class': data['metric_text'],
                'is_active': True
            }
        )
        
        # Clear existing features and add new ones
        package.features.all().delete()
        for i, feat_text in enumerate(data['features']):
            PackageFeature.objects.create(
                package=package,
                text=feat_text,
                order=i
            )
        
        status = "Created" if p_created else "Updated"
        print(f"{status} package: {package.name}")

if __name__ == "__main__":
    import_placement_services()
    print("Placement services import completed!")
