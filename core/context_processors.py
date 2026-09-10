from social_links.models import SocialLink
from portfolio.models import SiteSettings, Section


def site_context(request):
    """
    Barcha sahifalarda kerak bo'ladigan umumiy ma'lumotlar:
    sayt sozlamalari, ijtimoiy havolalar va navigatsiya bo'limlari.
    """
    sections = list(Section.objects.all())
    return {
        "site": SiteSettings.load(),
        "social_links": SocialLink.objects.all(),
        "footer_social_links": SocialLink.objects.all(),
        "sections": {s.key: s for s in sections},
        "nav_sections": [s for s in sections if s.is_visible and s.show_in_nav],
    }
