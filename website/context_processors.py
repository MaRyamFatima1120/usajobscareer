from .models import SitePopup, SiteConfiguration

def popup_context(request):
    """
    Returns the most recently created active popup.
    """
    active_popup = SitePopup.objects.filter(is_active=True).order_by('-created_at').first()
    return {
        'active_popup': active_popup
    }

def site_config(request):
    """
    Returns the site-wide configuration.
    """
    return {
        'site_config': SiteConfiguration.load()
    }
