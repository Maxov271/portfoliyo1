from django.db import models
from django.utils.text import slugify


class BlogType(models.Model):
    """/api/v1/blog-types/ -> blog postlar toifalari (kategoriyalari)."""
    name = models.CharField("Nomi", max_length=100, unique=True)
    slug = models.SlugField("Slug", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Blog turi"
        verbose_name_plural = "Blog turlari"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Blog(models.Model):
    """
    /api/v1/blog/         -> ro'yxat (search, type, page bilan filtrlanadi)
    /api/v1/blog/<id>/    -> bitta post
    """
    title = models.CharField("Sarlavha", max_length=255)
    slug = models.SlugField("Slug", max_length=280, unique=True, blank=True)
    image = models.ImageField("Rasm", upload_to="blog/", blank=True, null=True)
    description = models.TextField("Qisqacha tavsif", blank=True)
    content = models.TextField("Matn (kontent)")
    type = models.ForeignKey(BlogType, verbose_name="Turi", related_name="blogs",
                              on_delete=models.SET_NULL, null=True, blank=True)
    views = models.PositiveIntegerField("Ko'rishlar soni", default=0)
    is_published = models.BooleanField("Chop etilgan", default=True)
    created_at = models.DateTimeField("Yaratilgan sana", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan sana", auto_now=True)

    class Meta:
        verbose_name = "Blog posti"
        verbose_name_plural = "Blog postlari"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
