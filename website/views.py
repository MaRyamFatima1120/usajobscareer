from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
import json
from django.db.models import Count, Prefetch, Q
from .models import QuizSubmission, ContactSubmission, CareerCategory, CareerArticle, CareerExpert, ServiceCategory, ServicePackage, PackageFeature, EmergencyConsultation


def homepage(request):
    """Render the homepage"""
    return render(request, 'pages/resume_services.html')


def resume_services(request):
    """Render the resume services page"""
    return render(request, 'pages/resume_services.html')


def job_placement_services(request):
    """Render the job placement services page with dynamic data"""
    from .models import ServicePackage, ServiceCategory, PackageFeature, MonthlyInsight, SuccessStory
    
    # Ensure category exists
    category, _ = ServiceCategory.objects.get_or_create(
        slug='job-placement-services',
        defaults={'name': 'Job Placement Services', 'description': 'Comprehensive job placement packages'}
    )

    # Ensure existing Career Advancement Blueprint record is updated to golden border and button
    ServicePackage.objects.filter(slug='career-advancement-blueprint').update(border_color_class='border-secondary', btn_class='btn-secondary')

    # Auto-populate 6 tiered packages if success metric fields are missing
    if ServicePackage.objects.filter(category=category, success_metric_label__isnull=False).count() < 5:
        # Clear existing old sample ones in this category to ensure clean 6 tiers
        ServicePackage.objects.filter(category=category).delete()

        # 1. Starter
        p1 = ServicePackage.objects.create(
            category=category,
            name="Starter Placement Blueprint",
            slug="starter-placement-blueprint",
            price=1497.00,
            original_price=1897.00,
            num_job_applications=50,
            application_duration="1 Month Support",
            target_sector="GS-5 to GS-9 & Entry Private Sector",
            description="Perfect for early-career professionals seeking federal or private sector entry with tailored document submissions.",
            badge_text="ENTRY LEVEL",
            border_color_class="border-primary",
            btn_class="btn-primary",
            success_metric_label="Placement Success Rate",
            success_metric_value="88%",
            success_metric_subtext="Average time to interview: 24 days",
            metric_bg_class="bg-primary-50",
            metric_text_class="text-primary-900",
            icon_svg='<svg class="w-8 h-8 text-primary" fill="currentColor" viewBox="0 0 20 20"><path d="M13 6a3 3 0 11-6 0 3 3 0 016 0zM18 8a2 2 0 11-4 0 2 2 0 014 0zM14 15a4 4 0 00-8 0v3h8v-3zM6 8a2 2 0 11-4 0 2 2 0 014 0zM16 18v-3a5.972 5.972 0 00-.75-2.906A3.005 3.005 0 0119 15v3h-3zM4.75 12.094A5.973 5.973 0 004 15v3H1v-3a3 3 0 013.75-2.906z"/></svg>',
            order=1
        )
        for i, f_text in enumerate([
            "50 Job Applications Submitted",
            "Tailored Resume & Cover Letter for Each Job",
            "USAJOBS Profile Setup & Optimization",
            "Weekly Progress Tracking & Reporting",
            "1 Month Dedicated Career Support"
        ]):
            PackageFeature.objects.create(package=p1, text=f_text, order=i)

        # 2. Career Advancement
        p2 = ServicePackage.objects.create(
            category=category,
            name="Career Advancement Blueprint",
            slug="career-advancement-blueprint",
            price=2497.00,
            original_price=2997.00,
            num_job_applications=110,
            application_duration="2 Months Support",
            target_sector="GS-11 to GS-12 & Mid-Level Private Sector",
            description="Accelerate your mid-level career with expanded application volume and dedicated interview preparation.",
            badge_text="POPULAR",
            border_color_class="border-secondary",
            btn_class="btn-secondary",
            success_metric_label="Salary Growth",
            success_metric_value="+$18.5K",
            success_metric_subtext="Average salary increase post-placement",
            metric_bg_class="bg-accent-50",
            metric_text_class="text-accent-900",
            icon_svg='<svg class="w-8 h-8 text-accent" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M12 7a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0V8.414l-4.293 4.293a1 1 0 01-1.414 0L8 10.414l-4.293 4.293a1 1 0 01-1.414-1.414l5-5a1 1 0 011.414 0L11 10.586 14.586 7H12z" clip-rule="evenodd"/></svg>',
            order=2
        )
        for i, f_text in enumerate([
            "110 Job Applications Submitted",
            "Tailored Resume & KSA Integration for Each Job",
            "2 Months Dedicated Career Support",
            "2 Mock Interview Practice Sessions",
            "Direct Recruiter & HR Outreach"
        ]):
            PackageFeature.objects.create(package=p2, text=f_text, order=i)

        # 3. Senior Professional
        p3 = ServicePackage.objects.create(
            category=category,
            name="Senior Professional Blueprint",
            slug="senior-professional-blueprint",
            price=3497.00,
            original_price=4197.00,
            num_job_applications=180,
            application_duration="3 Months Support",
            target_sector="GS-13 to GS-14 & Senior Manager Private Sector",
            description="Designed for experienced professionals targeting senior government grades or high-paying corporate management roles.",
            badge_text="SENIOR LEVEL",
            border_color_class="border-primary",
            btn_class="btn-primary",
            success_metric_label="Interview Invitation Rate",
            success_metric_value="94%",
            success_metric_subtext="Within first 45 days of campaign",
            metric_bg_class="bg-primary-50",
            metric_text_class="text-primary-900",
            icon_svg='<svg class="w-8 h-8 text-primary" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/></svg>',
            order=3
        )
        for i, f_text in enumerate([
            "180 Job Applications Submitted",
            "Tailored Executive Documents & ECQs Prep",
            "3 Months Dedicated Career Support",
            "Unlimited Interview Coaching Sessions",
            "Salary & Benefit Negotiation Strategy"
        ]):
            PackageFeature.objects.create(package=p3, text=f_text, order=i)

        # 4. Executive Dominance
        p4 = ServicePackage.objects.create(
            category=category,
            name="Executive Dominance Blueprint",
            slug="executive-dominance-blueprint",
            price=4997.00,
            original_price=5997.00,
            num_job_applications=250,
            application_duration="6 Months Support",
            target_sector="GS-15, SES & C-Suite / VP Private Sector",
            description="Our premium executive service offering high-volume strategic submissions and direct headhunter introductions.",
            badge_text="EXECUTIVE",
            border_color_class="border-secondary",
            btn_class="btn-secondary",
            success_metric_label="Executive Placement Rate",
            success_metric_value="96.5%",
            success_metric_subtext="Direct SES & C-Suite placements",
            metric_bg_class="bg-secondary-50",
            metric_text_class="text-secondary-900",
            icon_svg='<svg class="w-8 h-8 text-secondary" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>',
            order=4
        )
        for i, f_text in enumerate([
            "250 Job Applications Submitted",
            "Complete SES / ECQ Portfolio Development",
            "6 Months Dedicated Executive Support",
            "Direct Headhunter & Executive Search Access",
            "Advanced Compensation Package Structuring"
        ]):
            PackageFeature.objects.create(package=p4, text=f_text, order=i)

        # 5. Ultimate Guarantee
        p5 = ServicePackage.objects.create(
            category=category,
            name="Ultimate Guarantee Blueprint",
            slug="ultimate-guarantee-blueprint",
            price=6997.00,
            original_price=8997.00,
            num_job_applications=350,
            application_duration="Until Hired (12 Months Max)",
            target_sector="All GS Levels & Executive C-Suite",
            description="The ultimate peace-of-mind package. We partner with you, submitting up to 350 tailored applications until you secure a job offer.",
            badge_text="BEST VALUE - SAVE $2000",
            border_color_class="border-success-600",
            btn_class="btn-primary",
            success_metric_label="Placement Guarantee",
            success_metric_value="100%",
            success_metric_subtext="We partner with you until hired",
            metric_bg_class="bg-success-50",
            metric_text_class="text-success-900",
            icon_svg='<svg class="w-8 h-8 text-success-600" fill="currentColor" viewBox="0 0 20 20"><path d="M9 2a1 1 0 000 2h2a1 1 0 100-2H9z"/><path fill-rule="evenodd" d="M4 5a2 2 0 012-2 3 3 0 003 3h2a3 3 0 003-3 2 2 0 012 2v11a2 2 0 01-2 2H6a2 2 0 01-2-2V5zm3 4a1 1 0 000 2h.01a1 1 0 100-2H7zm3 0a1 1 0 000 2h3a1 1 0 100-2h-3zm-3 4a1 1 0 100 2h.01a1 1 0 100-2H7zm3 0a1 1 0 100 2h3a1 1 0 100-2h-3z" clip-rule="evenodd"/></svg>',
            order=5
        )
        for i, f_text in enumerate([
            "Up to 350 Job Applications Submitted",
            "100% Placement Support Until You Are Hired",
            "Priority 24/7 Dedicated Senior Strategist",
            "Complete Dual-Track (Federal + Civilian) Execution",
            "Massive $2,000 Bundle Discount Applied"
        ]):
            PackageFeature.objects.create(package=p5, text=f_text, order=i)

        # 6. Elite Lifetime
        p6 = ServicePackage.objects.create(
            category=category,
            name="Elite Lifetime Career Partner",
            slug="elite-lifetime-career-partner",
            price=9997.00,
            original_price=12997.00,
            num_job_applications=500,
            application_duration="Lifetime / Ongoing Support",
            target_sector="VIP C-Suite, SES & Board Positions",
            description="For elite leaders who want an ongoing, lifetime career management partner to handle every career transition and board placement.",
            badge_text="VIP ELITE",
            border_color_class="border-slate-900",
            btn_class="btn-primary",
            success_metric_label="Long-term Career ROI",
            success_metric_value="350%+",
            success_metric_subtext="Ongoing board & executive transitions",
            metric_bg_class="bg-slate-100",
            metric_text_class="text-slate-900",
            icon_svg='<svg class="w-8 h-8 text-slate-900" fill="currentColor" viewBox="0 0 20 20"><path d="M10.394 2.08a1 1 0 00-.788 0l-7 3a1 1 0 000 1.84L5.25 8.051a.999.999 0 01.356-.257l4-1.714a1 1 0 11.788 1.838L7.667 9.088l1.94.831a1 1 0 00.787 0l7-3a1 1 0 000-1.838l-7-3zM3.31 9.397L5 10.12v4.102a8.969 8.969 0 00-1.05-.174 1 1 0 01-.89-.89 11.115 11.115 0 01.25-3.762zM9.3 16.573A9.026 9.026 0 007 14.935v-3.957l1.818.78a3 3 0 002.364 0l5.508-2.361a11.026 11.026 0 01.25 3.762 1 1 0 01-.89.89 8.968 8.968 0 00-5.35 2.524 1 1 0 01-1.4 0z"/></svg>',
            order=6
        )
        for i, f_text in enumerate([
            "Up to 500 Job Applications Submitted Over Time",
            "Lifetime Career Management & Board Placement",
            "Personal Public Relations & Thought Leadership",
            "VIP Access to Unadvertised Global Opportunities",
            "Comprehensive Wealth & Compensation Advisory"
        ]):
            PackageFeature.objects.create(package=p6, text=f_text, order=i)

    placement_packages = ServicePackage.objects.filter(
        category__slug='job-placement-services', 
        is_active=True
    ).prefetch_related('features').order_by('order')
    
    monthly_insight = MonthlyInsight.load()
    
    # Auto-populate initial success stories if none exist

    if not SuccessStory.objects.exists():
        SuccessStory.objects.create(
            client_name="Marcus Johnson",
            client_title="Senior Analyst, Department of Defense",
            quote="The dual-market strategy opened doors I never knew existed. I went from struggling with USAJOBS to having multiple federal offers.",
            salary_increase="$31K Increase",
            career_transition="GS-13 to GS-14",
            image_url="https://images.unsplash.com/photo-1663720527180-4c60a78fe3b7?q=80&w=800&auto=format&fit=crop",
            video_url="https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ForBiggerBlazes.mp4",
            order=1
        )
        SuccessStory.objects.create(
            client_name="Lisa Chen",
            client_title="VP of Operations, Tech Fortune 500",
            quote="Their strategic positioning transformed how I presented myself. I landed my dream executive role in just 3 weeks.",
            salary_increase="$45K Increase",
            career_transition="Director to VP",
            image_url="https://images.unsplash.com/photo-1659353219808-39d96fb9dc91?q=80&w=800&auto=format&fit=crop",
            video_url="https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/ElevatorSolo.mp4",
            order=2
        )

    success_stories = SuccessStory.objects.filter(is_active=True).order_by('order', '-created_at')
    
    return render(request, 'pages/job_placement_services.html', {
        'placement_packages': placement_packages,
        'monthly_insight': monthly_insight,
        'success_stories': success_stories
    })


def career_advice(request):
    """Render the career advice page with search and filtering"""
    query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    
    # Base querysets
    categories_qs = CareerCategory.objects.filter(is_active=True)
    articles_qs = CareerArticle.objects.filter(is_published=True)
    
    # Filter by search query if provided
    if query:
        articles_qs = articles_qs.filter(
            Q(title__icontains=query) | 
            Q(excerpt__icontains=query) | 
            Q(content__icontains=query)
        )
    
    # Filter by category if provided
    active_category = None
    if category_slug:
        try:
            active_category = CareerCategory.objects.get(slug=category_slug, is_active=True)
            articles_qs = articles_qs.filter(category=active_category)
        except CareerCategory.DoesNotExist:
            pass

    # Get categories that have at least one published article (matching the search if applicable)
    categories = categories_qs.annotate(
        num_articles=Count('articles', filter=Q(articles__is_published=True))
    ).filter(num_articles__gt=0).order_by('order', 'name')

    featured_articles = CareerArticle.objects.filter(
        is_featured=True, 
        is_published=True
    ).select_related('expert').order_by('order', '-created_at')
    
    # If searching or filtering, we might want to return all matching articles in a list
    search_results = None
    if query or category_slug:
        search_results = articles_qs.select_related('category', 'expert').order_by('order', '-created_at')

    experts = CareerExpert.objects.filter(is_active=True).order_by('order', 'name')
    
    career_data = {
        'featured_articles': featured_articles,
        'categories': categories,
        'experts': experts,
        'search_results': search_results,
        'query': query,
        'active_category': active_category,
    }
    
    return render(request, 'pages/career_advice.html', {'career_data': career_data})


def category_articles(request, category_slug):
    """Render all articles for a specific category"""
    from .models import CareerCategory
    
    # Find the category
    try:
        category = CareerCategory.objects.get(slug=category_slug, is_active=True)
    except CareerCategory.DoesNotExist:
        from django.http import Http404
        raise Http404("Category not found")
    
    all_categories = CareerCategory.objects.filter(is_active=True).order_by('order', 'name')
    
    context = {
        'category': category,
        'all_categories': all_categories
    }
    return render(request, 'pages/category_articles.html', context)


def article_detail(request, category_slug, article_slug):
    """Render a specific article detail page"""
    from .models import CareerCategory, CareerArticle
    
    # Find the article
    try:
        article = CareerArticle.objects.get(slug=article_slug, category__slug=category_slug, is_published=True)
        category = article.category
        # Increment view count
        article.views_count += 1
        article.save()
    except CareerArticle.DoesNotExist:
        from django.http import Http404
        raise Http404("Article not found")
    
    # Get related articles from the same category
    related_articles = CareerArticle.objects.filter(category=category, is_published=True).exclude(id=article.id).order_by('order', '-created_at')[:3]
    all_categories = CareerCategory.objects.filter(is_active=True).order_by('order', 'name')
    
    context = {
        'article': article,
        'category': category,
        'related_articles': related_articles,
        'all_categories': all_categories
    }
    return render(request, 'pages/article_detail.html', context)


def about(request):
    """Render the about page"""
    return render(request, 'pages/about.html')


def contact(request):
    """Render the contact page"""
    return render(request, 'pages/contact.html')


def packages(request, category_slug=None):
    """Render the packages page with dynamic data from database and search/filter"""
    from .models import ServicePackage
    ServicePackage.objects.filter(slug='career-advancement-blueprint').update(border_color_class='border-secondary', btn_class='btn-secondary')
    query = request.GET.get('q', '').strip()
    category_filter = request.GET.get('category', '').strip()
    section_jump = request.GET.get('section', '').strip()

    # Use the slug from URL if provided
    active_category_slug = category_slug or category_filter

    # Fetch active categories
    categories_qs = ServiceCategory.objects.filter(is_active=True)
    
    # Base package queryset
    packages_qs = ServicePackage.objects.filter(is_active=True)

    # Filter by search query
    if query:
        packages_qs = packages_qs.filter(
            Q(name__icontains=query) | 
            Q(description__icontains=query)
        )

    # If we have a category filter (path or query), filter the packages
    # BUT if we have a section jump, we want to show everything so we can scroll
    if active_category_slug and not section_jump:
        packages_qs = packages_qs.filter(category__slug=active_category_slug)

    # Prefetch logic
    service_categories = categories_qs.prefetch_related(
        Prefetch(
            'packages',
            queryset=packages_qs.order_by('order').prefetch_related(
                Prefetch('features', queryset=PackageFeature.objects.all().order_by('order'))
            )
        )
    ).order_by('order', 'name')
    
    # Filter out categories with no packages ONLY if searching
    if query:
        service_categories = [cat for cat in service_categories if cat.packages.exists()]
    elif active_category_slug and not section_jump:
        # If filtering by category, only show that category
        service_categories = [cat for cat in service_categories if cat.slug == active_category_slug]

    # All categories for the filter bar
    all_service_categories = ServiceCategory.objects.filter(is_active=True).order_by('order', 'name')

    # All packages for the calculator
    all_packages = ServicePackage.objects.filter(is_active=True).order_by('price')
    
    context = {
        'service_categories': service_categories,
        'all_service_categories': all_service_categories,
        'all_packages': all_packages,
        'search_query': query,
        'active_category_slug': active_category_slug,
        'target_section': section_jump
    }
    return render(request, 'pages/packages.html', context)


def privacy_policy(request):
    """Render the privacy policy page"""
    from .models import PrivacyPolicy
    policy = PrivacyPolicy.load()
    return render(request, 'pages/privacy_policy.html', {'policy': policy})


PACKAGES_DATA = {
    'complete_bundle': {
        'name': 'Complete Career Blueprint Bundle',
        'price': 397,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=1000&auto=format&fit=crop',
        'description': 'The ultimate package covering both federal and civilian markets for maximum opportunity.',
        'features': [
            'Federal & Civilian Resumes',
            'KSA Narratives & Assessments',
            'Complete LinkedIn Overhaul',
            'Market Dominance Strategy'
        ]
    },
    'federal_blueprint': {
        'name': 'Federal Blueprint',
        'price': 297,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Everything needed to navigate USAJOBS and secure federal government positions.',
        'features': [
            'USAJOBS 5-Page Resume',
            'Questionnaire Assessment Prep',
            'GS-Level Targeting',
            'Federal Keyword Optimization'
        ]
    },
    'civilian_blueprint': {
        'name': 'Civilian Blueprint',
        'price': 197,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'Stand out in the private sector with modern, ATS-optimized strategies.',
        'features': [
            'Modern ATS Resume Design',
            'Recruiter Visibility Strategy',
            'Salary Negotiation Guide',
            'Value Proposition Letter'
        ]
    },
    'veterans_blueprint': {
        'name': 'Veterans Blueprint',
        'price': 247,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1579389083078-4e7018379f7e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expert translation of military service into high-demand civilian skills.',
        'features': [
            'MOS/AFSC to Civilian Translation',
            'Veteran Hiring Authorities',
            'Demilitarized Language'
        ]
    },
    'transition_blueprint': {
        'name': 'Transition Blueprint',
        'price': 247,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?q=80&w=1000&auto=format&fit=crop',
        'description': 'Strategic rebranding for professionals pivoting to new industries.',
        'features': [
            'Transferable Skills Audit',
            'Industry Pivot Cover Letter',
            'Gap/Transition Explanation'
        ]
    },
    # Standalone Services
    'standalone_federal': {
        'name': 'Standalone Federal Resume',
        'price': 247,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'USAJOBS-optimized federal resume.',
        'features': [
            'USAJOBS Compliance',
            'Keyword Optimization',
            'Narrative Writing'
        ]
    },
    'civilian_resume': {
        'name': 'Civilian Resume',
        'price': 147,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'ATS-optimized resume and professional cover letter.',
        'features': [
            'ATS Optimization',
            'Professional Cover Letter',
            'Tech & Creative Formats'
        ]
    },
    'academic_cv': {
        'name': 'Academic CV',
        'price': 197,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?q=80&w=1000&auto=format&fit=crop',
        'description': 'Comprehensive curriculum vitae for academic and research roles.',
        'features': [
            'Publication Lists',
            'Grant Writing Focus',
            'Academic Standards'
        ]
    },
    'military_resume': {
        'name': 'Military Resume',
        'price': 197,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1579389083078-4e7018379f7e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expert translation of military service for professional civilian roles.',
        'features': [
            'Skill Translation',
            'Demilitarized Language',
            'Corporate Alignment'
        ]
    },
    'resume_conversion': {
        'name': 'Resume Conversion',
        'price': 147,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Transform your existing resume for a new sector.',
        'features': [
            'Federal to Civilian',
            'Civilian to Federal',
            'Gap Analysis'
        ]
    },
    # LinkedIn Profile Makeover
    'linkedin_optimization': {
        'name': 'LinkedIn Optimization',
        'price': 147,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1616469829581-73993eb86b02?q=80&w=1000&auto=format&fit=crop',
        'description': 'Professional LinkedIn profile overhaul to boost visibility and attract recruiters.',
        'features': [
            'Headline & About Section',
            'Skills & Endorsements',
            'SEO Optimization',
            'Recruiter Visibility'
        ]
    },
    'linkedin_management': {
        'name': 'LinkedIn Account Management',
        'price': 297,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1573163231162-8352cf20d44d?q=80&w=1000&auto=format&fit=crop',
        'description': 'Ongoing management of your LinkedIn presence to build authority and network.',
        'features': [
            'Content Strategy',
            'Network Growth',
            'Weekly Engagement',
            'Brand Positioning'
        ]
    },
    # Federal KSAs and Assessments
    'federal_ksa_writing': {
        'name': 'Federal KSA Writing',
        'price': 197,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1450101499163-c8848c66ca85?q=80&w=1000&auto=format&fit=crop',
        'description': 'Expertly written Knowledge, Skills, and Abilities (KSA) narratives that demonstrate your qualifications.',
        'features': [
            '3-5 Custom KSA Narratives',
            'Keyword Integration',
            'STAR Method Approach',
            'Agency-Specific Alignment'
        ]
    },
    'federal_assessment_prep': {
        'name': 'Federal Assessment Prep',
        'price': 147,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1434030216411-0b793f4b4173?q=80&w=1000&auto=format&fit=crop',
        'description': 'Comprehensive preparation for USAJOBS occupational questionnaires and assessments.',
        'features': [
            'Questionnaire Strategy',
            'Competency Analysis',
            'Answer Optimization',
            'Self-Rating Guidance'
        ]
    },
    # Services for Past Clients
    'resume_update_past': {
        'name': 'Resume Update (Past Clients Only)',
        'price': 99,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1586281380349-632531db7ed4?q=80&w=1000&auto=format&fit=crop',
        'description': 'Quick refresh for your existing résumé with updated content and formatting.',
        'features': [
            'Content Update',
            'Formatting Refresh',
            'Latest Achievement Integration',
            'Exclusively for Past Clients'
        ]
    },
    'opm_federal_conversion': {
        'name': 'OPM Federal Resume Conversion (Past Clients Only)',
        'price': 197,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1555421689-d68471e189f2?q=80&w=1000&auto=format&fit=crop',
        'description': 'Convert your existing résumé to the new 2-page OPM federal format.',
        'features': [
            'OPM Standards Compliance',
            '2-Page Optimization',
            'Strategic Layout',
            'Exclusively for Past Clients'
        ]
    },
    'interview_qa_outline': {
        'name': 'Interview Q&A Outline',
        'price': 147,
        'original_price': None,
        'image': 'https://images.unsplash.com/photo-1573497019940-1c28c88b4f3e?q=80&w=1000&auto=format&fit=crop',
        'description': 'Prepare for your interviews with a comprehensive Q&A outline tailored to your target role.',
        'features': [
            'Role-specific questions',
            'Sample answers',
            'Strategy tips'
        ]
    }
}

def checkout(request):
    """Render the checkout page with dynamic package details"""
    package_id = request.GET.get('package')
    if package_id:
        package_id = package_id.strip()
    
    print(f"DEBUG: Checkout requested for package_id: '{package_id}'")
    
    # Try to find package in database
    package_data = None
    if package_id:
        try:
            package_data = ServicePackage.objects.get(slug=package_id, is_active=True)
        except ServicePackage.DoesNotExist:
            print(f"DEBUG: Package with slug '{package_id}' not found in database.")

    context = {
        'package': package_data,
        'package_id': package_id
    }
    return render(request, 'pages/checkout.html', context)


def quiz_submission(request):
    """Handle quiz submission and save lead data"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            print("Received Data:", data) # Debugging
            QuizSubmission.objects.create(
                name=data.get('name'),
                email=data.get('email'),
                career_level=data.get('career_level'),
                target_sector=data.get('target_sector'),
                challenge=data.get('challenge'),
                resume_status=data.get('resume_status'),
                timeline=data.get('timeline'),
                recommended_package=data.get('recommended_package')
            )
            return JsonResponse({'status': 'success', 'message': 'Quiz results saved successfully'})
        except Exception as e:
            print("Error saving quiz:", str(e)) # Debugging
            return JsonResponse({'status': 'error', 'message': f"Server Error: {str(e)}"}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=405)


def contact_submission(request):
    """Handle contact form submission"""
    if request.method == 'POST':
        try:
            # Check if it's multipart/form-data (for file uploads)
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            phone_number = request.POST.get('phone_number')
            preferred_contact_method = request.POST.get('preferred_contact_method')
            career_focus = request.POST.get('career_focus')
            current_situation = request.POST.get('current_situation')
            services = request.POST.getlist('services')
            preferred_date = request.POST.get('preferred_date')
            preferred_time = request.POST.get('preferred_time')
            message = request.POST.get('message')
            resume = request.FILES.get('resume')

            if not full_name or not email:
                return JsonResponse({'status': 'error', 'message': 'Full name and email are required'}, status=400)

            ContactSubmission.objects.create(
                full_name=full_name,
                email=email,
                phone_number=phone_number,
                preferred_contact_method=preferred_contact_method,
                career_focus=career_focus,
                current_situation=current_situation,
                services_of_interest=services,
                preferred_date=preferred_date if preferred_date else None,
                preferred_time=preferred_time,
                message=message,
                resume=resume
            )
            return JsonResponse({'status': 'success', 'message': 'Thank you! Your message has been sent.'})
        except Exception as e:
            print(f"Error in contact_submission: {str(e)}")
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)

from .models import ResumeScan, ResumeAnalysisRequest

def upload_resume_scan(request):
    if request.method == 'POST' and request.FILES.get('file'):
        try:
            file = request.FILES['file']
            # Create record
            scan = ResumeScan.objects.create(file=file)
            return JsonResponse({
                'status': 'success', 
                'message': 'File uploaded successfully',
                'id': scan.id
            })
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'No file found'}, status=400)


def resume_analysis_submission(request):
    """Handle resume analysis form submission"""
    if request.method == 'POST':
        try:
            print("Processing Resume Analysis Submission...") # Debug log
            full_name = request.POST.get('full_name')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            career_level = request.POST.get('career_level')
            target_sector = request.POST.get('target_sector')
            
            print(f"Received data: Name={full_name}, Email={email}, keys={request.POST.keys()}") # Debug log

            resume = request.FILES.get('resume')

            if not full_name:
                print("Missing full_name")
                return JsonResponse({'status': 'error', 'message': 'Full name is required'}, status=400)
            
            if not email:
                print("Missing email")
                return JsonResponse({'status': 'error', 'message': 'Email is required'}, status=400)

            ResumeAnalysisRequest.objects.create(
                full_name=full_name,
                email=email,
                phone=phone,
                career_level=career_level,
                target_sector=target_sector,
                resume=resume
            )
            print("Successfully saved resume analysis request") # Debug log
            return JsonResponse({'status': 'success', 'message': 'Analysis request received successfully'})
        except Exception as e:
            print(f"Error in resume_analysis_submission: {str(e)}") # Debug log
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)


def login_page(request):
    """Render the login page"""
    if request.user.is_authenticated:
        return redirect('website:homepage')
    return render(request, 'pages/login.html')


def signup_page(request):
    """Render the signup page"""
    if request.user.is_authenticated:
        return redirect('website:homepage')
    return render(request, 'pages/signup.html')


def logout_user(request):
    """Handle user logout"""
    logout(request)
    return redirect('website:homepage')


def api_login(request):
    """API endpoint for user login"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return JsonResponse({'status': 'success', 'message': 'Logged in successfully'})
            else:
                return JsonResponse({'status': 'error', 'message': 'Invalid credentials'}, status=401)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)


def api_signup(request):
    """API endpoint for user registration"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')
            first_name = data.get('first_name', '')
            last_name = data.get('last_name', '')

            if User.objects.filter(username=username).exists():
                return JsonResponse({'status': 'error', 'message': 'Username already exists'}, status=400)
            
            if User.objects.filter(email=email).exists():
                return JsonResponse({'status': 'error', 'message': 'Email already exists'}, status=400)

            user = User.objects.create_user(
                username=username, 
                email=email, 
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            return JsonResponse({'status': 'success', 'message': 'Account created successfully'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)
from .models import NewsletterSubscription

def newsletter_subscribe(request):
    """Handle newsletter subscription via API"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            
            if not email or '@' not in email:
                return JsonResponse({'status': 'error', 'message': 'Please provide a valid email address'}, status=400)
            
            # Use get_or_create to avoid duplicates and handle re-subscriptions
            obj, created = NewsletterSubscription.objects.get_or_create(email=email)
            
            if not created and obj.is_active:
                return JsonResponse({'status': 'info', 'message': 'You are already subscribed!'})
            
            if not obj.is_active:
                obj.is_active = True
                obj.save()
            
            return JsonResponse({'status': 'success', 'message': 'Thank you for subscribing! Check your inbox soon.'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)

@csrf_exempt
def emergency_consultation(request):
    if request.method == 'POST':
        try:
            full_name = request.POST.get('full_name', '').strip()
            email = request.POST.get('email', '').strip()
            phone_number = request.POST.get('phone_number', '').strip()
            career_situation = request.POST.get('career_situation', '').strip()
            career_details = request.POST.get('career_details', '').strip()
            urgency = request.POST.get('urgency', 'next-day')

            if not all([full_name, email, phone_number, career_situation, career_details]):
                return JsonResponse({'status': 'error', 'message': 'All fields are required.'}, status=400)

            EmergencyConsultation.objects.create(
                full_name=full_name,
                email=email,
                phone_number=phone_number,
                career_situation=career_situation,
                career_details=career_details,
                urgency=urgency
            )
            return JsonResponse({'status': 'success', 'message': 'Your emergency request has been received. We will contact you as soon as possible.'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)
