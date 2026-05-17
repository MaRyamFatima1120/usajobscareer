import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
django.setup()

from website.models import Package

PACKAGES_DATA = {
    'complete_bundle': {
        'name': 'Complete Career Blueprint Bundle',
        'price': 397,
        'image': 'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=1000&auto=format&fit=crop',
        'description': 'The ultimate package covering both federal and civilian markets for maximum opportunity.',
        'features': ['Federal & Civilian Resumes', 'KSA Narratives & Assessments', 'Complete LinkedIn Overhaul', 'Market Dominance Strategy']
    },
    'federal_blueprint': {
        'name': 'Federal Blueprint',
        'price': 297,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Everything needed to navigate USAJOBS and secure federal government positions.',
        'features': ['USAJOBS 5-Page Resume', 'Questionnaire Assessment Prep', 'GS-Level Targeting', 'Federal Keyword Optimization']
    },
    'civilian_blueprint': {
        'name': 'Civilian Blueprint',
        'price': 197,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'Stand out in the private sector with modern, ATS-optimized strategies.',
        'features': ['Modern ATS Resume Design', 'Recruiter Visibility Strategy', 'Salary Negotiation Guide', 'Value Proposition Letter']
    }, n  
    'veterans_blueprint': {
        'name': 'Veterans Blueprint',
        'price': 247,
        'image': 'https://images.unsplash.com/photo-1579389083078-4e7018379f7e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expert translation of military service into high-demand civilian skills.',
        'features': ['MOS/AFSC to Civilian Translation', 'Veteran Hiring Authorities', 'Demilitarized Language']
    },
    'transition_blueprint': {
        'name': 'Transition Blueprint',
        'price': 247,
        'image': 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?q=80&w=1000&auto=format&fit=crop',
        'description': 'Strategic rebranding for professionals pivoting to new industries.',
        'features': ['Transferable Skills Audit', 'Industry Pivot Cover Letter', 'Gap/Transition Explanation']
    },
    'standalone_federal': {
        'name': 'Standalone Federal Resume',
        'price': 247,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'USAJOBS-optimized federal resume.',
        'features': ['USAJOBS Compliance', 'Keyword Optimization', 'Narrative Writing']
    },
    'civilian_resume': {
        'name': 'Civilian Resume',
        'price': 147,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'ATS-optimized resume and professional cover letter.',
        'features': ['ATS Optimization', 'Professional Cover Letter', 'Tech & Creative Formats']
    },
    'academic_cv': {
        'name': 'Academic CV',
        'price': 197,
        'image': 'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=1000&auto=format&fit=crop',
        'description': 'Comprehensive curriculum vitae for academic and research roles.',
        'features': ['Publication Lists', 'Grant Writing Focus', 'Academic Standards']
    },
    'military_resume': {
        'name': 'Military Resume',
        'price': 197,
        'image': 'https://images.unsplash.com/photo-1579389083078-4e7018379f7e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expert translation of military service for professional civilian roles.',
        'features': ['Skill Translation', 'Demilitarized Language', 'Corporate Alignment']
    },
    'resume_conversion': {
        'name': 'Resume Conversion',
        'price': 147,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Transform your existing resume for a new sector.',
        'features': ['Federal to Civilian', 'Civilian to Federal', 'Gap Analysis']
    },
    'linkedin_optimization': {
        'name': 'LinkedIn Optimization',
        'price': 147,
        'image': 'https://images.unsplash.com/photo-1616469829581-73993eb86b02?q=80&w=1000&auto=format&fit=crop',
        'description': 'Professional LinkedIn profile overhaul to boost visibility and attract recruiters.',
        'features': ['Headline & About Section', 'Skills & Endorsements', 'SEO Optimization', 'Recruiter Visibility']
    },
    'linkedin_management': {
        'name': 'LinkedIn Account Management',
        'price': 297,
        'image': 'https://images.unsplash.com/photo-1573163231162-8352cf20d44d?q=80&w=1000&auto=format&fit=crop',
        'description': 'Ongoing management of your LinkedIn presence to build authority and network.',
        'features': ['Content Strategy', 'Network Growth', 'Weekly Engagement', 'Brand Positioning']
    },
    'federal_ksa_writing': {
        'name': 'Federal KSA Writing',
        'price': 197,
        'image': 'https://images.unsplash.com/photo-1450101499163-c8848c66ca85?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expertly written Knowledge, Skills, and Abilities (KSA) narratives that demonstrate your qualifications.',
        'features': ['3-5 Custom KSA Narratives', 'Keyword Integration', 'STAR Method Approach', 'Agency-Specific Alignment']
    },
    'federal_assessment_prep': {
        'name': 'Federal Assessment Prep',
        'price': 147,
        'image': 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?q=80&w=1000&auto=format&fit=crop',
        'description': 'Comprehensive preparation for USAJOBS occupational questionnaires and assessments.',
        'features': ['Questionnaire Strategy', 'Competency Analysis', 'Answer Optimization', 'Self-Rating Guidance']
    },
    'resume_update_past': {
        'name': 'Resume Update (Past Clients Only)',
        'price': 99,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'Quick refresh for your existing résumé with updated content and formatting.',
        'features': ['Content Update', 'Formatting Refresh', 'Latest Achievement Integration', 'Exclusively for Past Clients']
    },
    'opm_federal_conversion': {
        'name': 'OPM Federal Resume Conversion (Past Clients Only)',
        'price': 197,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Convert your existing résumé to the new 2-page OPM federal format.',
        'features': ['OPM Standards Compliance', '2-Page Optimization', 'Strategic Layout', 'Exclusively for Past Clients']
    },
    'interview_qa_outline': {
        'name': 'Interview Q&A Outline',
        'price': 147,
        'image': 'https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Prepare for your interviews with a comprehensive Q&A outline tailored to your target role.',
        'features': ['Role-specific questions', 'Sample answers', 'Strategy tips']
    }
}

for pkg_id, data in PACKAGES_DATA.items():
    Package.objects.update_or_create(
        package_id=pkg_id,
        defaults={
            'name': data['name'],
            'price': data['price'],
            'image_url': data['image'],
            'description': data['description'],
            'features': data['features'],
            'is_active': True
        }
    )

print("Packages migrated successfully!")
