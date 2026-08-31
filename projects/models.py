from django.db import models
from django.utils.text import slugify


class Technology(models.Model):
    """Loyihalarda ishlatilgan texnologiya/tex-stack (masalan: Python, Django, Vue.js)."""
    name = models.CharField("Nomi", max_length=100, unique=True)
    slug = models.SlugField("Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Texnologiya"
        verbose_name_plural = "Texnologiyalar"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Project(models.Model):
    """
    /api/v1/projects/          -> ro'yxat (search, tech, page, page_size=9 bilan filtrlanadi)
    /api/v1/projects/<id>/     -> bitta loyiha
    """
    LAYOUT_FULL = "full"
    LAYOUT_HALF = "half"
    LAYOUT_CHOICES = [
        (LAYOUT_FULL, "Katta (butun kenglik)"),
        (LAYOUT_HALF, "Yarim kenglik"),
    ]

    title = models.CharField("Sarlavha", max_length=255)
    slug = models.SlugField("Slug", max_length=280, unique=True, blank=True)
    description = models.TextField("Qisqacha tavsif")
    content = models.TextField("To'liq tavsif", blank=True)
    image = models.ImageField("Rasm", upload_to="projects/", blank=True, null=True)
    tech = models.ManyToManyField(Technology, verbose_name="Texnologiyalar", related_name="projects", blank=True)
    github_url = models.URLField("GitHub havolasi", max_length=500, blank=True, null=True)
    demo_url = models.URLField("Demo havolasi", max_length=500, blank=True, null=True)
    is_published = models.BooleanField("Chop etilgan", default=True)
    is_featured = models.BooleanField("Bosh sahifada ko'rsatilsin", default=True)
    layout = models.CharField(
        "Portfolio katakcha o'lchami", max_length=10,
        choices=LAYOUT_CHOICES, default=LAYOUT_HALF,
    )
    order = models.PositiveIntegerField("Tartib raqami", default=0)
    created_at = models.DateTimeField("Yaratilgan sana", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan sana", auto_now=True)

    class Meta:
        verbose_name = "Loyiha"
        verbose_name_plural = "Loyihalar"
        ordering = ["order", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
