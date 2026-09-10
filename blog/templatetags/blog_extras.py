"""Blog uchun shablon filtrlari — Markdown -> xavfsiz HTML."""
from django import template
from django.utils.safestring import mark_safe
from django.utils.html import escape, linebreaks

register = template.Library()

try:
    import markdown as _md

    _MD = _md.Markdown(
        extensions=["extra", "sane_lists", "nl2br", "toc"],
        output_format="html",
    )
except Exception:  # pragma: no cover - markdown ixtiyoriy
    _MD = None


@register.filter(name="markdownify")
def markdownify(value):
    """
    Matnni Markdown sifatida HTMLga o'giradi. Kontent faqat admin tomonidan
    yoziladi, shuning uchun natija xavfsiz deb hisoblanadi. Markdown kutubxonasi
    bo'lmasa — oddiy paragraf/qator ajratishga o'tadi.
    """
    if not value:
        return ""
    if _MD is None:
        return mark_safe(linebreaks(escape(value)))
    _MD.reset()
    return mark_safe(_MD.convert(value))
