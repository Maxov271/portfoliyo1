from django.db import migrations


BLOG_DEFAULTS = dict(
    eyebrow="Blog",
    eyebrow_icon="las la-feather-alt",
    title="So'nggi <span>maqolalar</span>",
    title_highlight="",
    lead="",
    nav_label="Blog",
    nav_icon="las la-feather-alt",
    show_in_nav=True,
    is_visible=True,
)


def create_blog_section(apps, schema_editor):
    Section = apps.get_model("portfolio", "Section")
    if Section.objects.filter(key="blog").exists():
        return
    # Portfolio bo'limi bilan bir xil tartib raqami — u yangi (katta id) bo'lgani
    # uchun ro'yxatda va menyuda aynan portfoliodan keyin chiqadi.
    portfolio = Section.objects.filter(key="portfolio").first()
    order = portfolio.order if portfolio else 6
    Section.objects.create(key="blog", order=order, **BLOG_DEFAULTS)


def remove_blog_section(apps, schema_editor):
    Section = apps.get_model("portfolio", "Section")
    Section.objects.filter(key="blog").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0002_alter_section_key"),
    ]

    operations = [
        migrations.RunPython(create_blog_section, remove_blog_section),
    ]
