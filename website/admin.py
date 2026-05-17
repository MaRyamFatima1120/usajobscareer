from django.contrib import admin
from .models import (
    QuizSubmission, ResumeScan, ContactSubmission, ResumeAnalysisRequest, 
    CareerCategory, CareerArticle, CareerExpert, SitePopup,
    ServiceCategory, ServicePackage, PackageFeature, NewsletterSubscription,
    SiteConfiguration, MonthlyInsight, PrivacyPolicy, EmergencyConsultation,
    SuccessStory
)

# Customize admin titles
admin.site.site_header = "USAJobsCareer Administration"
admin.site.site_title = "USAJobsCareer Admin Portal"
admin.site.index_title = "Welcome to USAJobsCareer Dashboard"

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'career_focus', 'current_situation', 'services_summary', 'created_at')
    list_filter = ('career_focus', 'current_situation', 'preferred_contact_method', 'created_at')
    search_fields = ('full_name', 'email', 'phone_number', 'message')
    readonly_fields = ('created_at',)
    
    def services_summary(self, obj):
        if obj.services_of_interest:
            return ", ".join(obj.services_of_interest)
        return "Not selected"
    services_summary.short_description = 'Services'
    
    fieldsets = (
        ('Personal Info', {
            'fields': ('full_name', 'email', 'phone_number', 'preferred_contact_method')
        }),
        ('Professional Context', {
            'fields': ('career_focus', 'current_situation', 'services_of_interest')
        }),
        ('Consultation & Message', {
            'fields': ('preferred_date', 'preferred_time', 'message', 'resume')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )

@admin.register(QuizSubmission)
class QuizSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'career_level', 'target_sector', 'timeline', 'recommended_package', 'created_at')
    list_filter = ('recommended_package', 'career_level', 'created_at')
    search_fields = ('name', 'email', 'career_level')
    readonly_fields = ('name', 'email', 'career_level', 'target_sector', 'challenge', 
                      'resume_status', 'timeline', 'recommended_package', 'created_at')
    fieldsets = (
        ('Candidate Information', {
            'fields': (('name', 'email'), 'created_at')
        }),
        ('Quiz Responses', {
            'fields': ('career_level', 'target_sector', 'challenge', 'resume_status', 'timeline'),
            'classes': ('wide', 'extrapretty'),
        }),
        ('System Recommendation', {
            'fields': ('recommended_package',),
            'classes': ('collapse',),
        }),
    )
    ordering = ('-created_at',)

@admin.register(ResumeScan)
class ResumeScanAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'file_link')
    readonly_fields = ('created_at', 'extracted_text')
    ordering = ('-created_at',)
    def file_link(self, obj):
        if obj.file:
            return f"{obj.file.name}"
        return "No File"

@admin.register(ResumeAnalysisRequest)
class ResumeAnalysisRequestAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'career_level', 'target_sector', 'created_at')
    list_filter = ('career_level', 'target_sector', 'created_at')
    search_fields = ('full_name', 'email')
    readonly_fields = ('created_at',)

@admin.register(CareerCategory)
class CareerCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description')

@admin.register(CareerExpert)
class CareerExpertAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'specialty', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'title', 'specialty', 'bio')

@admin.register(CareerArticle)
class CareerArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'is_featured', 'is_published', 'views_count', 'published_date')
    list_filter = ('category', 'is_featured', 'is_published', 'author', 'published_date')
    list_editable = ('is_featured', 'is_published')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'excerpt', 'content')
    date_hierarchy = 'published_date'
    readonly_fields = ('views_count', 'created_at', 'updated_at', 'published_date')
    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'title', 'slug', 'expert', 'author', 'author_title', 'author_image', 'image')
        }),
        ('Content', {
            'fields': ('excerpt', 'content')
        }),
        ('Metadata & Status', {
            'fields': ('read_time', 'is_featured', 'is_published', 'order', 'views_count')
        }),
        ('Featured Styling (Carousel)', {
            'fields': ('bg_gradient', 'category_class', 'btn_class'),
            'classes': ('collapse',),
            'description': 'These styles only apply when the article is featured in the carousel.'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'published_date'),
            'classes': ('collapse',)
        }),
    )

@admin.register(SitePopup)
class SitePopupAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'delay_seconds', 'created_at')
    list_editable = ('is_active', 'delay_seconds')
    
    fieldsets = (
        ('Popup Content', {
            'fields': ('image', 'button_link', 'title', 'description')
        }),
        ('Settings', {
            'fields': ('is_active', 'delay_seconds')
        }),
    )

@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description')

class FeatureInline(admin.TabularInline):
    model = PackageFeature
    extra = 3

@admin.register(ServicePackage)
class ServicePackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'order', 'is_active')
    list_filter = ('category', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description')
    inlines = [FeatureInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'name', 'slug', 'description', 'icon_svg')
        }),
        ('Pricing & Media', {
            'fields': ('price', 'original_price', 'image_url', 'image')
        }),
        ('Styling & Status', {
            'fields': ('border_color_class', 'btn_class', 'badge_text', 'order', 'is_active')
        }),
        ('Success Metrics', {
            'fields': ('success_metric_label', 'success_metric_value', 'success_metric_subtext', 'metric_bg_class', 'metric_text_class'),
            'classes': ('collapse',),
        }),
    )
@admin.register(NewsletterSubscription)
class NewsletterSubscriptionAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_at', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('email',)
    readonly_fields = ('created_at',)
    actions = ['mark_active', 'mark_inactive', 'send_newsletter_action']

    def mark_active(self, request, queryset):
        queryset.update(is_active=True)
    mark_active.short_description = "Mark selected as Active"

    def mark_inactive(self, request, queryset):
        queryset.update(is_active=False)
    mark_inactive.short_description = "Mark selected as Inactive"

    def send_newsletter_action(self, request, queryset):
        # This is where we would redirect to a page to compose an email
        # For now, let's just show a success message as a placeholder
        count = queryset.count()
        self.message_user(request, f"Feature coming soon! (Selection: {count} emails ready to send)")
    send_newsletter_action.short_description = "Send Newsletter (Placeholder)"

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'email_address', 'updated_at')
    
    def has_add_permission(self, request):
        return not SiteConfiguration.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(MonthlyInsight)
class MonthlyInsightAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'updated_at')
    
    def has_add_permission(self, request):
        return not MonthlyInsight.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(PrivacyPolicy)
class PrivacyPolicyAdmin(admin.ModelAdmin):
    list_display = ('title', 'updated_at')
    
    def has_add_permission(self, request):
        return not PrivacyPolicy.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(EmergencyConsultation)
class EmergencyConsultationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'career_situation', 'urgency', 'is_reviewed', 'created_at')
    list_filter = ('urgency', 'is_reviewed', 'created_at')
    list_editable = ('is_reviewed',)
    search_fields = ('full_name', 'email', 'career_situation', 'career_details')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    fieldsets = (
        ('Client Info', {
            'fields': ('full_name', 'email', 'phone_number')
        }),
        ('Emergency Details', {
            'fields': ('career_situation', 'career_details', 'urgency')
        }),
        ('Status', {
            'fields': ('is_reviewed', 'created_at')
        }),
    )

@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'client_title', 'salary_increase', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('client_name', 'client_title', 'quote', 'salary_increase', 'career_transition')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Client Information', {
            'fields': ('client_name', 'client_title', 'salary_increase', 'career_transition')
        }),
        ('Testimonial Content', {
            'fields': ('quote',)
        }),
        ('Media (Headshot & Video)', {
            'fields': ('image', 'image_url', 'video_file', 'video_url'),
            'description': 'Upload files directly from your computer or provide external URLs.'
        }),
        ('Settings', {
            'fields': ('order', 'is_active', 'created_at')
        }),
    )
