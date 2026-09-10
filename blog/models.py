import re

from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class BlogType(models.Model):
    """Blog postlar toifalari (kategoriyalari)."""
    name = models.CharField("Nomi", max_length=100, unique=True)
    slug = models.SlugField("Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Blog turi"
        verbose_name_plural = "Blog turlari"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name) or "turkum"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return f"{reverse('blog:list')}?type={self.slug}"


class BlogQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True)

    def for_user(self, user):
        """Staff bo'lmagan foydalanuvchiga faqat chop etilganlarni ko'rsatadi."""
        if user and user.is_authenticated and user.is_staff:
            return self
        return self.published()


class Blog(models.Model):
    """
    /blog/          -> ro'yxat (q, type, page bilan filtrlanadi)
    /blog/<slug>/   -> bitta post
    """
    title = models.CharField("Sarlavha", max_length=255)
    slug = models.SlugField("Slug", max_length=280, unique=True, blank=True)
    image = models.ImageField("Muqova rasm", upload_to="blog/", blank=True, null=True)
    description = models.TextField(
        "Qisqacha tavsif", blank=True,
        help_text="Ro'yxatda va qidiruv natijalarida ko'rinadi. Bo'sh bo'lsa — matn boshidan olinadi.",
    )
    content = models.TextField(
        "Matn (kontent)",
        help_text="Markdown qo'llab-quvvatlanadi: ## sarlavha, **qalin**, - ro'yxat, "
                  "[havola](https://...), ```kod``` va h.k.",
    )
    type = models.ForeignKey(BlogType, verbose_name="Turkum", related_name="blogs",
                             on_delete=models.SET_NULL, null=True, blank=True)
    views = models.PositiveIntegerField("Ko'rishlar soni", default=0)
    is_published = models.BooleanField("Chop etilgan", default=True)
    is_featured = models.BooleanField(
        "Bosh sahifada ko'rsatilsin", default=True,
        help_text="Bosh sahifadagi «Blog» bo'limida so'nggi maqolalar shundan olinadi.",
    )
    created_at = models.DateTimeField("Yaratilgan sana", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan sana", auto_now=True)

    objects = BlogQuerySet.as_manager()

    class Meta:
        verbose_name = "Blog posti"
        verbose_name_plural = "Blog postlari"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or "maqola"
            slug, n = base, 2
            while Blog.objects.exclude(pk=self.pk).filter(slug=slug).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("blog:detail", args=[self.slug])

    @property
    def excerpt(self):
        """Ro'yxat uchun qisqa matn — description bo'lmasa kontentdan."""
        if self.description:
            return self.description
        plain = re.sub(r"[#*`>_\-\[\]()!]", "", self.content)
        return plain.strip()

    @property
    def reading_time(self):
        """Taxminiy o'qish vaqti (daqiqa), ~180 so'z/daqiqa."""
        words = len(re.findall(r"\S+", self.content))
        return max(1, round(words / 180))
