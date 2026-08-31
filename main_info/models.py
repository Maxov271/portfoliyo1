from django.db import models


class MainInfo(models.Model):
    """
    Sayt bosh sahifasidagi asosiy ma'lumot (bitta yozuv sifatida ishlatiladi).
    /api/v1/main-info/  ->  {"id":1,"name":...,"photo":...,"text":...}
    """
    name = models.CharField("Ism familiya", max_length=255)
    photo = models.ImageField("Rasm", upload_to="main/", blank=True, null=True)
    text = models.TextField("Tavsif (bio)")

    class Meta:
        verbose_name = "Asosiy ma'lumot"
        verbose_name_plural = "Asosiy ma'lumot"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Har doim faqat bitta MainInfo yozuvi bo'lishini ta'minlaymiz (singleton)
        if not self.pk and MainInfo.objects.exists():
            self.pk = MainInfo.objects.first().pk
        super().save(*args, **kwargs)
