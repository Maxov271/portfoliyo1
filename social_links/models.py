from django.db import models


class SocialLink(models.Model):
    """
    /api/v1/social-links/ -> [{"id":1,"app":"telegram","url":"https://t.me/..."}]
    """
    APP_CHOICES = [
        ("telegram", "Telegram"),
        ("instagram", "Instagram"),
        ("github", "GitHub"),
        ("youtube", "YouTube"),
        ("linkedin", "LinkedIn"),
        ("facebook", "Facebook"),
        ("twitter", "Twitter / X"),
        ("website", "Veb-sayt"),
    ]

    app = models.CharField("Ilova/tarmoq", max_length=50, choices=APP_CHOICES)
    url = models.URLField("Havola (link)", max_length=500)
    order = models.PositiveIntegerField("Tartib raqami", default=0)

    ICON_CLASSES = {
        "telegram": "lab la-telegram-plane",
        "instagram": "lab la-instagram",
        "github": "lab la-github",
        "youtube": "lab la-youtube",
        "linkedin": "lab la-linkedin-in",
        "facebook": "lab la-facebook-f",
        "twitter": "lab la-twitter",
        "website": "las la-globe",
    }

    class Meta:
        verbose_name = "Ijtimoiy tarmoq havolasi"
        verbose_name_plural = "Ijtimoiy tarmoq havolalari"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.get_app_display()}: {self.url}"

    @property
    def icon_class(self):
        return self.ICON_CLASSES.get(self.app, "las la-link")
