import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'usajobscareers.settings')
django.setup()

from website.models import CareerExpert, CareerArticle, CareerCategory

# Update experts
sarah = CareerExpert.objects.filter(name='Sarah Mitchell').first()
if sarah:
    sarah.name = 'Waqar A.'
    sarah.save()
    CareerArticle.objects.filter(author='Sarah Mitchell').update(author='Waqar A.', expert=sarah)

michael = CareerExpert.objects.filter(name='Michael Rodriguez').first()
if michael:
    michael.name = 'Tazeen F.'
    michael.save()
    CareerArticle.objects.filter(author='Michael Rodriguez').update(author='Tazeen F.', expert=michael)

jennifer = CareerExpert.objects.filter(name='Jennifer Thompson').first()
if jennifer:
    # Assign Jennifer's articles to Tazeen F.
    if michael:
        CareerArticle.objects.filter(expert=jennifer).update(expert=michael, author='Tazeen F.')
    jennifer.delete()

# Create Job Placement Services Category and Articles
cat, _ = CareerCategory.objects.get_or_create(
    name='Job Placement Services',
    slug='job-placement-services',
    defaults={'description': 'Expert insights to help you secure top roles in both federal and civilian markets with our job placement strategies.'}
)

# Article 1 content
content1 = """
<p>In today's highly competitive job market, an effective job placement service is more than simply matching a resume to a job description. It requires a profound understanding of industry trends, keyword optimization, and an intricate knowledge of human resources processes and applicant tracking systems (ATS).</p>
<h3>1. Deep Industry Alignment</h3>
<p>When seeking placement in federal or corporate sectors, having specialized knowledge is key. For example, federal jobs on USAJOBS require strict OPM guidelines adherence, whereas civilian ATS look for specific action verbs and quantifiable impact. A top-tier placement service understands these nuances and adapts your profile accordingly.</p>
<h3>Relevant Tips:</h3>
<ul>
<li><strong>Targeted Resumes:</strong> Never use a one-size-fits-all resume. Tailor your focus to either federal or civilian, utilizing distinct formats for each.</li>
<li><strong>Quantify Achievements:</strong> Emphasize metrics. Instead of saying "Managed a team," state "Managed a 15-person team, increasing productivity by 25% over six months."</li>
<li><strong>Leverage Networking:</strong> Combine placement services with active LinkedIn outreach to amplify your visibility.</li>
</ul>
<p>By investing in a robust job placement service, candidates have seen their interview rates skyrocket. It is about working smarter, not harder.</p>
"""

art1, _ = CareerArticle.objects.get_or_create(
    slug='how-job-placement-services-accelerate-your-career',
    defaults={
        'title': 'How Job Placement Services Accelerate Your Career in 2026',
        'category': cat,
        'expert': sarah,
        'author': 'Waqar A.',
        'excerpt': 'Discover the proven methodologies behind successful job placement and how expert guidance drastically reduces the time it takes to land your dream job.',
        'content': content1,
        'read_time': '7 min read',
        'is_published': True,
        'image': 'https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?q=80&w=600&auto=format&fit=crop'
    }
)

# Article 2 content
content2 = """
<p>Transitioning into a new role or stepping up to an executive level can be daunting. The truth is, highly qualified candidates fail everyday simply because their strategies don't align with the hiring algorithms. Job placement services close this gap by directly addressing the pain points of modern recruitment.</p>
<h3>The Difference Between Applying and Strategizing</h3>
<p>Submitting hundreds of applications blindly is a path to burnout. Real placement strategies involve analyzing your specialized experience, optimizing for precise OPM narratives (for federal roles), and ensuring your LinkedIn profile is an active lead generator.</p>
<h3>Relevant Tips:</h3>
<ul>
<li><strong>Master the ATS:</strong> Ensure your documents use the exact keywords outlined in the job vacancy. The initial screening is almost always automated.</li>
<li><strong>Prepare for Behavioral Interviews:</strong> Use the STAR method (Situation, Task, Action, Result) to map out your past successes so you are ready when the placement service secures your interview.</li>
</ul>
<p>Working with dedicated professionals means having a tailored blueprint. Let the experts navigate the complexities of hiring while you focus on acing the interview.</p>
"""

art2, _ = CareerArticle.objects.get_or_create(
    slug='why-highly-qualified-candidates-need-placement-services',
    defaults={
        'title': 'Why Highly Qualified Candidates Still Need Placement Services',
        'category': cat,
        'expert': michael,
        'author': 'Tazeen F.',
        'excerpt': 'Explore why even the most experienced professionals struggle with ATS algorithms and how placement services bridge the gap between qualification and hiring.',
        'content': content2,
        'read_time': '6 min read',
        'is_published': True,
        'image': 'https://images.unsplash.com/photo-1560472354-b33ff0c44a43?q=80&w=600&auto=format&fit=crop'
    }
)

print('Successfully updated articles and created Job Placement Services content.')
