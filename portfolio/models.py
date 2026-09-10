"""
Sayt mazmunini to'liq admin paneldan boshqarish uchun modellar.

"Drake" bir sahifali portfolio shabloni asosida — deyarli har bir matn,
raqam, rasm va bo'lim admin paneldan tahrirlanadi.
"""
from django.db import models


# ---------------------------------------------------------------------------
# Umumiy sozlamalar (singleton)
# ---------------------------------------------------------------------------
class SiteSettings(models.Model):
    """Sayt bo'ylab ishlatiladigan umumiy sozlamalar. Faqat bitta yozuv."""

    brand_name = models.CharField(
        "Brend nomi (logo matni)", max_length=100, default="Murodbek"
    )
    logo = models.ImageField(
        "Logo rasmi (ixtiyoriy)", upload_to="site/", blank=True, null=True,
        help_text="Agor yuklansa, matn o'rniga shu rasm ko'rsatiladi.",
    )
    designation = models.CharField(
        "Kasb / lavozim (sidebar)", max_length=120,
        default="Full Stack Python Dasturchi",
    )

    email = models.EmailField("Aloqa e-mail", default="hello@example.com")
    phone = models.CharField("Telefon (ixtiyoriy)", max_length=50, blank=True)
    location = models.CharField(
        "Manzil / joylashuv", max_length=150, default="Toshkent, O'zbekiston"
    )
    copyright_text = models.CharField(
        "Mualliflik huquqi matni", max_length=200,
        default="© 2026 Murodbek Rashidov. Barcha huquqlar himoyalangan.",
    )

    hire_me_label = models.CharField(
        "«Bog'lanish» tugmasi matni", max_length=60, default="Bog'lanish"
    )
    hire_me_url = models.CharField(
        "«Bog'lanish» tugmasi havolasi", max_length=200, default="#contact"
    )
    cv_file = models.FileField(
        "CV / rezyume fayli (ixtiyoriy)", upload_to="site/", blank=True, null=True
    )

    primary_color = models.CharField(
        "Asosiy rang (HEX)", max_length=9, default="#28e98c"
    )
    show_color_switcher = models.BooleanField(
        "Rang almashtirgichni ko'rsatish", default=True
    )

    background_video = models.FileField(
        "Fon videosi (ixtiyoriy)", upload_to="site/", blank=True, null=True,
        help_text="Yuklanmasa, standart video ishlatiladi.",
    )
    show_background_video = models.BooleanField("Fon videosini ko'rsatish", default=True)

    favicon = models.ImageField(
        "Favicon (ixtiyoriy)", upload_to="site/", blank=True, null=True
    )
    meta_title = models.CharField(
        "SEO sarlavha (title)", max_length=200,
        default="Murodbek Rashidov — Full Stack Python Dasturchi",
    )
    meta_description = models.TextField(
        "SEO tavsif (meta description)",
        default="Murodbek Rashidov — Full Stack Python dasturchisi va kiberxavfsizlik ixlosmandi.",
    )

    class Meta:
        verbose_name = "Umumiy sozlama"
        verbose_name_plural = "Umumiy sozlamalar"

    def __str__(self):
        return "Sayt sozlamalari"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


# ---------------------------------------------------------------------------
# Bo'lim sarlavhalari / ko'rinishi / navigatsiya
# ---------------------------------------------------------------------------
class Section(models.Model):
    """
    Har bir bosh sahifa bo'limining sarlavhasi, «ko'z ilg'amas» matni,
    navigatsiyadagi nomi va ko'rinishini boshqaradi.
    """

    HOME = "home"
    ABOUT = "about"
    RESUME = "resume"
    SERVICES = "services"
    SKILLS = "skills"
    PORTFOLIO = "portfolio"
    BLOG = "blog"
    TESTIMONIAL = "testimonial"
    PRICING = "pricing"
    CONTACT = "contact"

    KEY_CHOICES = [
        (HOME, "Bosh (Hero)"),
        (ABOUT, "Men haqimda"),
        (RESUME, "Rezyume"),
        (SERVICES, "Xizmatlar"),
        (SKILLS, "Ko'nikmalar"),
        (PORTFOLIO, "Portfolio"),
        (BLOG, "Blog"),
        (TESTIMONIAL, "Fikrlar"),
        (PRICING, "Narxlar"),
        (CONTACT, "Aloqa"),
    ]

    # Menyu bosilganda bir sahifadagi bo'limga emas, alohida sahifaga
    # o'tadigan bo'limlar (scroll emas, oddiy havola).
    PAGE_SECTIONS = {BLOG}

    key = models.CharField("Bo'lim", max_length=20, choices=KEY_CHOICES, unique=True)
    eyebrow = models.CharField("Kichik sarlavha (eyebrow)", max_length=80, blank=True)
    eyebrow_icon = models.CharField(
        "Eyebrow ikonkasi (Line Awesome klass)", max_length=60, blank=True,
        default="las la-circle",
    )
    title = models.CharField(
        "Asosiy sarlavha", max_length=255, blank=True,
        help_text="HTML ruxsat etiladi (masalan <br>).",
    )
    title_highlight = models.CharField(
        "Sarlavhaning ajratilgan qismi", max_length=120, blank=True,
        help_text="Asosiy rangda ko'rsatiladi (sarlavha oxiriga qo'shiladi).",
    )
    lead = models.TextField("Kirish matni (paragraf)", blank=True)

    nav_label = models.CharField("Menyudagi nomi", max_length=40, blank=True)
    nav_icon = models.CharField(
        "Menyu ikonkasi (Line Awesome klass)", max_length=60, blank=True,
        default="las la-circle",
    )
    show_in_nav = models.BooleanField("Menyuda ko'rsatilsin", default=True)
    is_visible = models.BooleanField("Bo'lim ko'rsatilsin", default=True)
    order = models.PositiveIntegerField("Tartib", default=0)

    class Meta:
        verbose_name = "Bo'lim (sarlavha/menyu)"
        verbose_name_plural = "Bo'limlar (sarlavha/menyu)"
        ordering = ["order", "id"]

    def __str__(self):
        return self.get_key_display()

    @property
    def is_page_link(self):
        """True — menyu elementi alohida sahifaga o'tadi (scroll emas)."""
        return self.key in self.PAGE_SECTIONS


# ---------------------------------------------------------------------------
# Hero bo'limidagi raqamli faktlar (10+ yil, 50+ loyiha, ...)
# ---------------------------------------------------------------------------
class HeroStat(models.Model):
    value = models.CharField("Qiymat", max_length=20, help_text="masalan: 10+")
    label = models.CharField("Izoh", max_length=120, help_text="masalan: Yillik tajriba")
    order = models.PositiveIntegerField("Tartib", default=0)
    is_visible = models.BooleanField("Ko'rsatilsin", default=True)

    class Meta:
        verbose_name = "Hero — fakt/raqam"
        verbose_name_plural = "Hero — faktlar/raqamlar"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.value} — {self.label}"


# ---------------------------------------------------------------------------
# Rezyume (Ta'lim va Tajriba) — davr + ichida bir nechta yozuv
# ---------------------------------------------------------------------------
class ResumeItem(models.Model):
    period = models.CharField("Davr", max_length=60, help_text="masalan: 2024 — Hozirgi")
    order = models.PositiveIntegerField("Tartib", default=0)
    is_visible = models.BooleanField("Ko'rsatilsin", default=True)

    class Meta:
        verbose_name = "Rezyume — davr"
        verbose_name_plural = "Rezyume — davrlar"
        ordering = ["order", "-id"]

    def __str__(self):
        return self.period


class ResumeLine(models.Model):
    item = models.ForeignKey(
        ResumeItem, on_delete=models.CASCADE, related_name="lines", verbose_name="Davr"
    )
    role = models.CharField("Lavozim / yo'nalish", max_length=160)
    organization = models.CharField("Tashkilot / joy", max_length=160, blank=True)
    url = models.URLField("Havola (ixtiyoriy)", blank=True)
    order = models.PositiveIntegerField("Tartib", default=0)

    class Meta:
        verbose_name = "Rezyume — yozuv"
        verbose_name_plural = "Rezyume — yozuvlar"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.role} — {self.organization}"


# ---------------------------------------------------------------------------
# Xizmatlar / mutaxassisliklar
# ---------------------------------------------------------------------------
class Service(models.Model):
    icon_class = models.CharField(
        "Ikonka (Line Awesome klass)", max_length=60, default="las la-code"
    )
    title = models.CharField("Nomi", max_length=120)
    description = models.TextField("Tavsif")
    meta_label = models.CharField(
        "Qo'shimcha izoh (ixtiyoriy)", max_length=80, blank=True,
        help_text="masalan: 24 loyiha",
    )
    url = models.CharField("Havola (ixtiyoriy)", max_length=200, blank=True)
    order = models.PositiveIntegerField("Tartib", default=0)
    is_visible = models.BooleanField("Ko'rsatilsin", default=True)

    class Meta:
        verbose_name = "Xizmat"
        verbose_name_plural = "Xizmatlar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


# ---------------------------------------------------------------------------
# Ko'nikmalar
# ---------------------------------------------------------------------------
class Skill(models.Model):
    name = models.CharField("Nomi", max_length=80)
    icon_class = models.CharField(
        "Ikonka (Line Awesome klass, ixtiyoriy)", max_length=60, blank=True,
        default="lab la-python",
    )
    image = models.ImageField(
        "Ikonka rasmi (ixtiyoriy)", upload_to="skills/", blank=True, null=True,
        help_text="Yuklansa, Line Awesome ikonkasi o'rniga ishlatiladi.",
    )
    percent = models.PositiveIntegerField("Foiz (%)", default=80)
    order = models.PositiveIntegerField("Tartib", default=0)
    is_visible = models.BooleanField("Ko'rsatilsin", default=True)

    class Meta:
        verbose_name = "Ko'nikma"
        verbose_name_plural = "Ko'nikmalar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# Mijozlar fikri
# ---------------------------------------------------------------------------
class Testimonial(models.Model):
    name = models.CharField("Ism familiya", max_length=120)
    role = models.CharField("Lavozim", max_length=120, blank=True)
    company = models.CharField(
        "Kompaniya (ajratilgan)", max_length=120, blank=True,
        help_text="Asosiy rangda ko'rsatiladi.",
    )
    avatar = models.ImageField("Rasm", upload_to="testimonials/", blank=True, null=True)
    quote = models.TextField("Fikr matni")
    link_url = models.CharField("«Loyiha» havolasi (ixtiyoriy)", max_length=200, blank=True)
    order = models.PositiveIntegerField("Tartib", default=0)
    is_visible = models.BooleanField("Ko'rsatilsin", default=True)

    class Meta:
        verbose_name = "Mijoz fikri"
        verbose_name_plural = "Mijozlar fikrlari"
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------------
# Narx rejalari
# ---------------------------------------------------------------------------
class PricingPlan(models.Model):
    name = models.CharField("Reja nomi", max_length=60)
    note = models.CharField("Qisqa izoh", max_length=160, blank=True)
    price = models.CharField("Narx", max_length=30, help_text="masalan: $49")
    unit = models.CharField("Birlik", max_length=30, blank=True, help_text="masalan: / soat")
    cta_label = models.CharField("Tugma matni", max_length=60, default="Shu rejani tanlash")
    cta_url = models.CharField("Tugma havolasi", max_length=200, default="#contact")
    is_featured = models.BooleanField("Ajratilgan reja", default=False)
    order = models.PositiveIntegerField("Tartib", default=0)
    is_visible = models.BooleanField("Ko'rsatilsin", default=True)

    class Meta:
        verbose_name = "Narx rejasi"
        verbose_name_plural = "Narx rejalari"
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


class PricingFeature(models.Model):
    plan = models.ForeignKey(
        PricingPlan, on_delete=models.CASCADE, related_name="features", verbose_name="Reja"
    )
    text = models.CharField("Xususiyat", max_length=200)
    order = models.PositiveIntegerField("Tartib", default=0)

    class Meta:
        verbose_name = "Narx rejasi — xususiyat"
        verbose_name_plural = "Narx rejasi — xususiyatlar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.text


# ---------------------------------------------------------------------------
# Aloqa formasi orqali kelgan xabarlar
# ---------------------------------------------------------------------------
class ContactMessage(models.Model):
    full_name = models.CharField("Ism familiya", max_length=150)
    email = models.EmailField("E-mail")
    phone = models.CharField("Telefon", max_length=50, blank=True)
    subject = models.CharField("Mavzu", max_length=150, blank=True)
    budget = models.CharField("Byudjet", max_length=80, blank=True)
    message = models.TextField("Xabar", blank=True)
    attachment = models.FileField("Ilova fayl", upload_to="contact/", blank=True, null=True)
    is_read = models.BooleanField("O'qilgan", default=False)
    created_at = models.DateTimeField("Kelgan vaqti", auto_now_add=True)

    class Meta:
        verbose_name = "Aloqa xabari"
        verbose_name_plural = "Aloqa xabarlari"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} <{self.email}>"
