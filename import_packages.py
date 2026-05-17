
import os
import django
import sys

# Set up Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
django.setup()

from website.models import ServiceCategory, ServicePackage, PackageFeature

PACKAGES_DATA = {
    'complete_bundle': {
        'name': 'Complete Bundle',
        'price': 397,
        'image': 'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=1000&auto=format&fit=crop',
        'description': 'The ultimate package covering both federal and civilian markets for maximum opportunity.',
        'features': ['Federal & Civilian Resumes', 'KSA Narratives & Assessments', 'Complete LinkedIn Overhaul', 'Market Dominance Strategy'],
        'category': 'Career Blueprints',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'federal_blueprint': {
        'name': 'Federal Blueprint',
        'price': 297,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Everything needed to navigate USAJOBS and secure federal government positions.',
        'features': ['USAJOBS 5-Page Resume', 'Questionnaire Assessment Prep', 'GS-Level Targeting', 'Federal Keyword Optimization'],
        'category': 'Career Blueprints',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 14v3m4-3v3m4-3v3M3 21h18M3 10h18M3 7l9-4 9 4M4 10h16v11H4V10z"></path></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'civilian_blueprint': {
        'name': 'Civilian Blueprint',
        'price': 197,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'Stand out in the private sector with modern, ATS-optimized strategies.',
        'features': ['Modern ATS Resume Design', 'Recruiter Visibility Strategy', 'Salary Negotiation Guide', 'Value Proposition Letter'],
        'category': 'Career Blueprints',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'veterans_blueprint': {
        'name': 'Veterans Blueprint',
        'price': 247,
        'image': 'https://images.unsplash.com/photo-1579389083078-4e7018379f7e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expert translation of military service into high-demand civilian skills.',
        'features': ['MOS/AFSC to Civilian Translation', 'Veteran Hiring Authorities', 'Demilitarized Language'],
        'category': 'Career Blueprints',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'transition_blueprint': {
        'name': 'Transition Blueprint',
        'price': 247,
        'image': 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?q=80&w=1000&auto=format&fit=crop',
        'description': 'Strategic rebranding for professionals pivoting to new industries.',
        'features': ['Transferable Skills Audit', 'Industry Pivot Cover Letter', 'Gap/Transition Explanation'],
        'category': 'Career Blueprints',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'standalone_federal': {
        'name': 'Standalone Federal Resume',
        'price': 247,
        'description': 'USAJOBS-optimized federal resume',
        'features': ['USAJOBS Compliance', 'Keyword Optimization', 'Narrative Writing'],
        'category': 'Standalone Services',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'civilian_resume': {
        'name': 'Civilian Resume',
        'price': 147,
        'description': 'ATS-optimized resume and professional cover letter.',
        'features': ['ATS Optimization', 'Professional Cover Letter', 'Tech & Creative Formats'],
        'category': 'Standalone Services',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 13.255A23.931 23.931 0 0112 15c-3.183 0-6.22-.62-9-1.745M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'academic_cv': {
        'name': 'Academic CV',
        'price': 197,
        'description': 'Comprehensive curriculum vitae for academic and research roles.',
        'features': ['Publication Lists', 'Grant Writing Focus', 'Academic Standards'],
        'category': 'Standalone Services',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'military_resume': {
        'name': 'Military Resume',
        'price': 197,
        'description': 'Expert translation of military service for professional civilian roles.',
        'features': ['Skill Translation', 'Demilitarized Language', 'Corporate Alignment'],
        'category': 'Standalone Services',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'resume_conversion': {
        'name': 'Resume Conversion',
        'price': 147,
        'description': 'Quick conversion service for past clients',
        'features': ['Federal to Civilian', 'Civilian to Federal', 'Gap Analysis'],
        'category': 'Standalone Services',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"></path></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'linkedin_optimization': {
        'name': 'LinkedIn Optimization',
        'price': 147,
        'description': 'Professional LinkedIn profile overhaul to boost visibility and attract recruiters.',
        'features': ['Headline & About Section', 'Skills & Endorsements', 'SEO Optimization', 'Recruiter Visibility'],
        'category': 'LinkedIn Profile Makeover',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 8a6 6 0 016 6v7h-4v-7a2 2 0 00-2-2 2 2 0 00-2 2v7h-4v-7a6 6 0 016-6zM2 9h4v12H2z" /><circle cx="4" cy="4" r="2" /></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'linkedin_management': {
        'name': 'LinkedIn Account Management',
        'price': 297,
        'description': 'Ongoing management of your LinkedIn presence to build authority and network.',
        'features': ['Content Strategy', 'Network Growth', 'Weekly Engagement', 'Brand Positioning'],
        'category': 'LinkedIn Profile Makeover',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" /></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'federal_ksa_writing': {
        'name': 'Federal KSA Writing',
        'price': 197,
        'description': 'Expertly written Knowledge, Skills, and Abilities narratives.',
        'features': ['3-5 Custom KSA Narratives', 'Keyword Integration', 'STAR Method Approach', 'Agency-Specific Alignment'],
        'category': 'Federal KSAs and Assessments',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" /></svg>',
        'border': 'border-secondary',
        'btn': 'btn-secondary'
    },
    'federal_assessment_prep': {
        'name': 'Federal Assessment Prep',
        'price': 147,
        'description': 'Prep for USAJOBS questionnaires and assessments.',
        'features': ['Questionnaire Strategy', 'Competency Analysis', 'Answer Optimization', 'Self-Rating Guidance'],
        'category': 'Federal KSAs and Assessments',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4" /></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'interview_qa_outline': {
        'name': 'Interview Q&A Outline',
        'price': 147,
        'description': 'Prepare for your interviews with a comprehensive Q&A outline.',
        'features': ['Role-specific questions', 'Sample answers', 'Strategy tips'],
        'category': 'Additional Services',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" /></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'rush_delivery': {
        'name': 'Rush Delivery (3-Day Turnaround)',
        'price': 100,
        'description': 'Prioritized delivery for tight deadlines.',
        'features': ['3-Day Delivery', 'Prioritized Queue'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" /></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'additional_format': {
        'name': 'Additional Resume Format',
        'price': 75,
        'description': 'Get both Federal and Civilian formats.',
        'features': ['Dual Market Compatibility'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'thank_you_letter': {
        'name': 'Thank you Letter',
        'price': 35,
        'description': 'Strategic post-interview appreciation letter.',
        'features': ['Post-Interview Follow-up'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'follow_up_letter': {
        'name': 'Follow-Up Letter',
        'price': 35,
        'description': 'Professional inquiry letter after non-response.',
        'features': ['Application Tracking'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'interview_coaching': {
        'name': 'Interview Coaching or Preparation',
        'price': 147,
        'description': 'Mock interview session & STAR-based strategy.',
        'features': ['Mock Interviews', 'STAR Method'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'experience_letter': {
        'name': 'Well-Written Experience Letter',
        'price': 97,
        'description': 'Formal documentation of previous role impacts.',
        'features': ['Proof of Experience'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'networking_letter': {
        'name': 'Networking Outreach Letter',
        'price': 47,
        'description': 'Cold-outreach messages to potential referrers.',
        'features': ['Refereel Network Building'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 20l4-16m2 16l4-16M6 9h14M4 15h14"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'rec_request': {
        'name': 'Recommendation Request Templates',
        'price': 47,
        'description': 'Templates for asking supervisors for letters.',
        'features': ['Professional Requests'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'professional_bio': {
        'name': 'Professional Bio',
        'price': 97,
        'description': 'Compelling narrative for speaker profiles/web.',
        'features': ['Storytelling Focus'],
        'category': 'Add-ons',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path></svg>',
        'border': 'border-primary',
        'btn': 'btn-primary'
    },
    'resume_update_past': {
        'name': 'Resume Update',
        'price': 99,
        'description': 'Quick refresh for your existing résumé with updated content and formatting.',
        'features': ['Content Update', 'Formatting Refresh', 'Latest Achievement Integration'],
        'category': 'Services for Past Clients',
        'icon': '<svg class="w-8 h-8 text-secondary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" /></svg>',
        'border': 'border-secondary/30',
        'btn': 'btn-secondary',
        'badge': 'Past Clients Only'
    },
    'opm_federal_conversion': {
        'name': 'OPM Federal Resume Conversion',
        'price': 197,
        'description': 'Convert your existing résumé to the new 2-page OPM federal format.',
        'features': ['OPM Standards Compliance', '2-Page Optimization', 'Strategic Layout'],
        'category': 'Services for Past Clients',
        'icon': '<svg class="w-8 h-8 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" /></svg>',
        'border': 'border-primary/30',
        'btn': 'btn-primary',
        'badge': 'Past Clients Only'
    }
}

def import_data():
    categories = {}
    cat_definitions = [
        {'name': 'Career Blueprints', 'desc': 'Specialized pathways for federal or civilian careers, including KSAs and Assessments.', 'slug': 'career-blueprints'},
        {'name': 'Standalone Services', 'desc': 'Individual services tailored to your needs', 'slug': 'standalone-services'},
        {'name': 'LinkedIn Profile Makeover', 'desc': 'Professional LinkedIn services to boost your online presence and network.', 'slug': 'linkedin-services'},
        {'name': 'Federal KSAs and Assessments', 'desc': 'Maximize your qualified ratings with expert writing for federal questionnaires and narratives.', 'slug': 'federal-ksas'},
        {'name': 'Additional Services', 'desc': 'Specialized support to elevate your career application and interview performance.', 'slug': 'additional-services'},
        {'name': 'Services for Past Clients', 'desc': 'Exclusive maintenance and conversion services available only to our existing client base.', 'slug': 'past-client-services'},
        {'name': 'Add-ons', 'desc': 'Premium services to complete your career toolkit.', 'slug': 'add-ons'}
    ]
    
    for i, defn in enumerate(cat_definitions):
        cat, created = ServiceCategory.objects.get_or_create(
            slug=defn['slug'],
            defaults={'name': defn['name'], 'description': defn['desc'], 'order': i}
        )
        categories[defn['name']] = cat

    for slug, data in PACKAGES_DATA.items():
        package, created = ServicePackage.objects.get_or_create(
            slug=slug,
            defaults={
                'category': categories[data['category']],
                'name': data['name'],
                'price': data['price'],
                'image_url': data.get('image'),
                'description': data['description'],
                'icon_svg': data['icon'],
                'border_color_class': data.get('border', 'border-primary'),
                'btn_class': data.get('btn', 'btn-primary'),
                'badge_text': data.get('badge'),
                'is_active': True
            }
        )
        if created:
            for i, feat in enumerate(data['features']):
                PackageFeature.objects.create(package=package, text=feat, order=i)

if __name__ == "__main__":
    import_data()
    print("Import completed!")
