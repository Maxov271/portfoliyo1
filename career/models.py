from django.db import models


class Career(models.Model):
    """
    Ishlagan/hamkor kompaniyalar logotiplari (marquee uchun).
    /api/v1/career/ -> [{"id":1,"name":"https://...","logo":"http://...","created_at":"..."}]
    """
    name = models.URLField("Kompaniya sayti (link)", max_length=500, blank=True, null=True)
    logo = models.ImageField("Logotip", upload_to="career/logos/")
    order = models.PositiveIntegerField("Tartib raqami", default=0)
    created_at = models.DateField("Yaratilgan sana", auto_now_add=True)

    class Meta:
        verbose_name = "Karyera (kompaniya)"
        verbose_name_plural = "Karyera (kompaniyalar)"
        ordering = ["order", "id"]

    def __str__(self):
        return self.name or f"Career #{self.pk}"
