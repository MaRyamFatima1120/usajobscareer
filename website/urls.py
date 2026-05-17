from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('homepage/', views.homepage, name='homepage_alt'),
    path('resume-services/', views.resume_services, name='resume_services'),
    path('job-placement-services/', views.job_placement_services, name='job_placement_services'),
    path('career-advice/', views.career_advice, name='career_advice'),
    path('career-advice/<slug:category_slug>/', views.category_articles, name='category_articles'),
    path('career-advice/<slug:category_slug>/<slug:article_slug>/', views.article_detail, name='article_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('packages/', views.packages, name='packages'),
    path('packages/<slug:category_slug>/', views.packages, name='packages'),
    path('privacy-policy/', views.privacy_policy, name='privacy_policy'),
    path('checkout/', views.checkout, name='checkout'),
    path('login/', views.login_page, name='login'),
    path('signup/', views.signup_page, name='signup'),
    path('logout/', views.logout_user, name='logout'),
    path('api/quiz-submission/', views.quiz_submission, name='quiz_submission'),
    path('api/upload-resume-scan/', views.upload_resume_scan, name='upload_resume_scan'),
    path('api/login/', views.api_login, name='api_login'),
    path('api/signup/', views.api_signup, name='api_signup'),
    path('api/contact/', views.contact_submission, name='contact_submission_api'),
    path('api/resume-analysis/', views.resume_analysis_submission, name='resume_analysis_submission'),
    path('api/newsletter-subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
    path('api/emergency-consultation/', views.emergency_consultation, name='emergency_consultation'),
]

