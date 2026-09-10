from social_links.models import SocialLink
from portfolio.models import SiteSettings, Section
from projects.models import Project
from blog.models import Blog


def site_context(request):
    """
    Barcha sahifalarda kerak bo'ladigan umumiy ma'lumotlar:
    sayt sozlamalari, ijtimoiy havolalar va navigatsiya bo'limlari.
    """
    sections = list(Section.objects.all())

    has_projects = Project.objects.filter(is_published=True).exists()
    has_blog = Blog.objects.filter(is_published=True).exists()

    def nav_ok(s):
        if not (s.is_visible and s.show_in_nav):
            return False
        # Ma'lumoti yo'q bo'limlar menyuda ko'rsatilmaydi (o'lik havola bo'lmasin)
        if s.key == Section.PORTFOLIO and not has_projects:
            return False
        if s.key == Section.BLOG and not has_blog:
            return False
        return True

    return {
        "site": SiteSettings.load(),
        "social_links": SocialLink.objects.all(),
        "footer_social_links": SocialLink.objects.all(),
        "sections": {s.key: s for s in sections},
        "nav_sections": [s for s in sections if nav_ok(s)],
    }
