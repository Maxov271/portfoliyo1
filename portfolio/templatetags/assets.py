"""mtime asosida cache-busting: {% asset 'css/style.css' %}."""
import os
from django import template
from django.conf import settings
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def asset(path):
    url = static(path)
    full = os.path.join(settings.BASE_DIR, "static", path)
    try:
        v = int(os.path.getmtime(full))
        return f"{url}?v={v}"
    except OSError:
        return url
