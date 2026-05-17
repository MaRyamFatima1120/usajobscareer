from django.db import models
from django.utils.text import slugify


class QuizSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    career_level = models.CharField(max_length=50)
    target_sector = models.CharField(max_length=50)
    challenge = models.CharField(max_length=100)
    resume_status = models.CharField(max_length=100)
    timeline = models.CharField(max_length=50)
    recommended_package = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

class ResumeScan(models.Model):
    file = models.FileField(upload_to='resumes/scans/')
    extracted_text = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resume Scan - {self.created_at.strftime('%Y-%m-%d %H:%M')}"

class ContactSubmission(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    preferred_contact_method = models.CharField(max_length=50, blank=True, null=True)
    career_focus = models.CharField(max_length=50)
    current_situation = models.CharField(max_length=100)
    services_of_interest = models.JSONField(default=list)
    resume = models.FileField(upload_to='contact_resumes/', blank=True, null=True)
    preferred_date = models.DateField(blank=True, null=True)
    preferred_time = models.CharField(max_length=50, blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.email}"

class ResumeAnalysisRequest(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    career_level = models.CharField(max_length=50)
    target_sector = models.CharField(max_length=50)
    resume = models.FileField(upload_to='resume_analysis/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis Request - {self.full_name}"


class CareerExpert(models.Model):
    """Career expert/author model"""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100, help_text="e.g., Senior Career Strategist")
    specialty = models.CharField(max_length=100, help_text="e.g., Federal Employment Specialist")
    bio = models.TextField()
    image = models.ImageField(upload_to='experts/', help_text="Expert's headshot")
    tags = models.JSONField(default=list, help_text="Skills/Tags (e.g., ['USAJOBS Expert', 'Security Clearance'])")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Career Expert"
        verbose_name_plural = "Career Experts"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class CareerCategory(models.Model):
    """Career advice category model"""
    name = models.CharField(max_length=100, help_text="Category name (e.g., Resume & Cover Letter)")
    slug = models.SlugField(max_length=100, unique=True, help_text="URL-friendly version (e.g., resume)")
    description = models.TextField(help_text="Brief description of this category")
    order = models.IntegerField(default=0, help_text="Display order (lower numbers appear first)")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Career Category"
        verbose_name_plural = "Career Categories"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class CareerArticle(models.Model):
    """Career advice article model"""
    category = models.ForeignKey(CareerCategory, on_delete=models.CASCADE, related_name='articles')
    expert = models.ForeignKey(CareerExpert, on_delete=models.SET_NULL, null=True, blank=True, related_name='articles')
    title = models.CharField(max_length=200, help_text="Article title")
    slug = models.SlugField(max_length=200, unique=True, help_text="URL-friendly version")
    excerpt = models.TextField(help_text="Short description/summary of the article")
    content = models.TextField(help_text="Full article content (HTML allowed)")
    image = models.ImageField(upload_to='career_advice/', help_text="Article featured image (Upload from computer)")
    
    # Text fallbacks (if expert is not selected)
    author = models.CharField(max_length=100, default="Career Expert")
    author_title = models.CharField(max_length=100, default="Career Specialist", blank=True)
    author_image = models.URLField(max_length=500, blank=True, null=True, help_text="Link to author's profile image")
    
    read_time = models.CharField(max_length=20, default="5 min read", help_text="Estimated reading time")
    is_featured = models.BooleanField(default=False, help_text="Show in featured carousel")
    is_published = models.BooleanField(default=True)
    views_count = models.IntegerField(default=0)
    order = models.IntegerField(default=0, help_text="Display order within category")
    
    # Styling fields for featured carousel
    bg_gradient = models.CharField(max_length=100, default="from-primary-50 to-secondary-100", blank=True)
    category_class = models.CharField(max_length=100, default="bg-primary text-white", blank=True)
    btn_class = models.CharField(max_length=100, default="btn-primary", blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_date = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Career Article"
        verbose_name_plural = "Career Articles"
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('website:article_detail', kwargs={
            'category_slug': self.category.slug,
            'article_slug': self.slug
        })


class SitePopup(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True, help_text="Popup title (Optional)")
    description = models.TextField(blank=True, null=True, help_text="Popup description (Optional)")
    image = models.ImageField(upload_to='popups/', blank=True, null=True, help_text="Advertisement Image (Optional)")
    button_text = models.CharField(max_length=50, default="Get Started", blank=True, null=True, help_text="Action button text")
    button_link = models.CharField(max_length=200, default="/contact/", blank=True, null=True, help_text="Link for the button (Optional)")
    is_active = models.BooleanField(default=True, help_text="Whether this popup is currently active")
    delay_seconds = models.IntegerField(default=3, help_text="Delay in seconds before the popup appears")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Site Popup"
        verbose_name_plural = "Site Popups"

    def __str__(self):
        return self.title or f"Popup #{self.pk}"

class ServiceCategory(models.Model):
    """Category for service packages (e.g., Career Blueprints, Standalone Services)"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

class ServicePackage(models.Model):
    """A service package managed via admin"""
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='packages')
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, help_text="Used as the package ID in URLs")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Unsplash or external image URL")
    image = models.ImageField(upload_to='packages/', blank=True, null=True)
    description = models.TextField()
    icon_svg = models.TextField(blank=True, null=True, help_text="Full SVG code or path for the icon")
    
    # Styling fields
    border_color_class = models.CharField(max_length=50, default="border-primary", help_text="CSS class for border (e.g., border-primary, border-secondary)")
    btn_class = models.CharField(max_length=50, default="btn-primary", help_text="CSS class for button (e.g., btn-primary, btn-secondary)")
    badge_text = models.CharField(max_length=50, blank=True, null=True, help_text="Optional ribbon/badge text (e.g., 'MOST POPULAR')")
    
    # Success Metric fields (for Job Placement Services section)
    success_metric_label = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., 'Success Rate'")
    success_metric_value = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., '92%' or '$28K'")
    success_metric_subtext = models.CharField(max_length=255, blank=True, null=True, help_text="e.g., 'Federal placement success'")
    metric_bg_class = models.CharField(max_length=50, default="bg-primary-50", help_text="CSS class for metric background (e.g., bg-primary-50, bg-accent-50)")
    metric_text_class = models.CharField(max_length=50, default="text-primary-900", help_text="CSS class for metric text (e.g., text-primary-900, text-accent-900)")
    
    num_job_applications = models.IntegerField(default=50, help_text="Number of job applications included")
    application_duration = models.CharField(max_length=100, default="30 Days", help_text="e.g., '30 Days', '3 Months', or 'Until Hired'")
    target_sector = models.CharField(max_length=100, default="Private Sector", help_text="e.g., 'GS-5 to GS-9', 'Senior Executive', etc.")
    includes_tailored_docs = models.BooleanField(default=True, help_text="Whether tailored resume/docs are included for each app")
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Service Package"
        verbose_name_plural = "Service Packages"
        ordering = ['category__order', 'order', 'name']

    def __str__(self):
        return f"{self.category.name} - {self.name}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

class PackageFeature(models.Model):
    """Individual features for a service package"""
    package = models.ForeignKey(ServicePackage, on_delete=models.CASCADE, related_name='features')
    text = models.CharField(max_length=255)
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name = "Package Feature"
        verbose_name_plural = "Package Features"
        ordering = ['order']

    def __str__(self):
        return self.text
class NewsletterSubscription(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Newsletter Subscription"
        verbose_name_plural = "Newsletter Subscriptions"

    def __str__(self):
        return self.email

class SiteConfiguration(models.Model):
    """Global configuration settings for the site"""
    phone_number = models.CharField(max_length=20, default="229-302-5886", help_text="Site-wide phone number")
    email_address = models.EmailField(default="support@usajobshire.net", help_text="Site-wide contact email")
    linkedin_link = models.URLField(max_length=500, blank=True, null=True, help_text="LinkedIn URL")
    twitter_link = models.URLField(max_length=500, blank=True, null=True, help_text="Twitter URL")
    facebook_link = models.URLField(max_length=500, blank=True, null=True, help_text="Facebook URL")
    pinterest_link = models.URLField(max_length=500, blank=True, null=True, help_text="Pinterest URL")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site Configuration"
        verbose_name_plural = "Site Configuration"

    def __str__(self):
        return "Site Configuration"

    def save(self, *args, **kwargs):
        # Force the singleton pattern
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class MonthlyInsight(models.Model):
    """Monthly updated metrics for Job Placement Services"""
    federal_success_rate = models.IntegerField(default=92)
    federal_placements_count = models.IntegerField(default=847)
    civilian_success_rate = models.IntegerField(default=96)
    civilian_placements_count = models.IntegerField(default=1243)
    
    avg_time_civilian = models.IntegerField(default=14, help_text="Average days for civilian")
    avg_time_federal = models.IntegerField(default=28, help_text="Average days for federal")
    avg_time_dual = models.IntegerField(default=18, help_text="Average days for dual-track")
    
    federal_avg_salary = models.CharField(max_length=50, default="$89K")
    civilian_avg_salary = models.CharField(max_length=50, default="$112K")
    
    federal_growth_rate = models.CharField(max_length=50, default="+12%")
    civilian_growth_rate = models.CharField(max_length=50, default="+18%")
    
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Monthly Insight"
        verbose_name_plural = "Monthly Insight"

    def __str__(self):
        return "Monthly Insight Settings"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class PrivacyPolicy(models.Model):
    """Content for the Privacy Policy page"""
    title = models.CharField(max_length=200, default="Privacy Policy")
    content = models.TextField(help_text="Full privacy policy content (HTML allowed)")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Privacy Policy"
        verbose_name_plural = "Privacy Policy"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class EmergencyConsultation(models.Model):
    """Emergency career consultation request"""
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    career_situation = models.CharField(max_length=200, help_text="Brief title of the emergency")
    career_details = models.TextField(help_text="Full details about the emergency career situation")
    urgency = models.CharField(
        max_length=20,
        choices=[('same-day', 'Same Day'), ('next-day', 'Next Day'), ('this-week', 'This Week')],
        default='next-day'
    )
    is_reviewed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Emergency Consultation"
        verbose_name_plural = "Emergency Consultations"
        ordering = ['-created_at']

    def __str__(self):
        return f"[URGENT] {self.full_name} - {self.career_situation}"


class SuccessStory(models.Model):
    """Client success stories / video testimonials"""
    client_name = models.CharField(max_length=100)
    client_title = models.CharField(max_length=200, help_text="e.g., Senior Analyst, Department of Defense")
    quote = models.TextField(help_text="Testimonial quote")
    salary_increase = models.CharField(max_length=50, blank=True, null=True, help_text="e.g., $31K Increase")
    career_transition = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., GS-13 to GS-14")
    
    # Media fields
    image = models.ImageField(upload_to='success_stories/images/', blank=True, null=True, help_text="Client Headshot (Upload from computer)")
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="Fallback Unsplash/External Image URL")
    
    video_file = models.FileField(upload_to='success_stories/videos/', blank=True, null=True, help_text="Upload video file (MP4/WebM)")
    video_url = models.URLField(max_length=500, blank=True, null=True, help_text="Or external video URL (e.g. YouTube/Vimeo/CDN/Direct MP4)")
    
    order = models.IntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True, help_text="Whether to show this story on the website")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Success Story"
        verbose_name_plural = "Success Stories"
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.client_name} - {self.client_title}"
