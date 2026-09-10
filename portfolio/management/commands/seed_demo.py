"""
Saytni bo'sh qoldirmaslik uchun namunaviy (demo) ma'lumotlar bilan to'ldiradi.

Ishga tushirish:
    python manage.py seed_demo

Buyruq idempotent — qayta ishga tushirilsa nusxa yaratmaydi, mavjudlarini
yangilaydi. Ism/tajriba kabi ma'lumotlar backend'dagi real ma'lumotlardan
olingan; ko'nikma va loyihalar namunaviy (admin paneldan tahrirlash mumkin).
"""
import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from main_info.models import MainInfo
from projects.models import Project, Technology
from blog.models import Blog, BlogType
from portfolio.models import (
    SiteSettings, Section, HeroStat, ResumeItem, ResumeLine,
    Service, Skill, PricingPlan, PricingFeature,
)

STATIC_IMG = Path(settings.BASE_DIR) / "static" / "images"


def media_copy(filename, subdir):
    """static/images/<filename> ni media/<subdir>/ ga ko'chiradi, nomini qaytaradi."""
    src = STATIC_IMG / filename
    if not src.exists():
        return ""
    dst_dir = Path(settings.MEDIA_ROOT) / subdir
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / filename
    if not dst.exists():
        shutil.copy(src, dst)
    return f"{subdir}/{filename}"


class Command(BaseCommand):
    help = "Saytni namunaviy ma'lumotlar bilan to'ldiradi (idempotent)."

    def handle(self, *args, **options):
        self.site_settings()
        self.sections()
        self.hero_stats()
        self.resume()
        self.services()
        self.skills()
        self.pricing()
        self.projects()
        self.blog()
        self.stdout.write(self.style.SUCCESS("✓ Demo ma'lumotlar tayyor."))

    # ------------------------------------------------------------------
    def site_settings(self):
        s = SiteSettings.load()
        s.brand_name = s.brand_name or "Murodbek"
        s.designation = "Full Stack Python Dasturchi"
        if not s.email or s.email == "hello@example.com":
            s.email = "hello@murodbek-rashidov.uz"
        s.location = "Toshkent, O'zbekiston"
        s.copyright_text = "© 2026 Murodbek Rashidov. Barcha huquqlar himoyalangan."
        s.hire_me_label = "Bog'lanish"
        s.hire_me_url = "#contact"
        s.primary_color = s.primary_color or "#28e98c"
        # Fon videosi katta hajmli — standart holatda o'chirilgan, kerak bo'lsa
        # admin paneldan yoqiladi.
        s.show_background_video = False
        s.meta_title = "Murodbek Rashidov — Full Stack Python Dasturchi"
        mi = MainInfo.objects.first()
        s.meta_description = (
            (mi.text[:180] if mi and mi.text else
             "Murodbek Rashidov — Full Stack Python dasturchisi va kiberxavfsizlik ixlosmandi.")
        )
        s.save()
        self.stdout.write("  · Umumiy sozlamalar")

    # ------------------------------------------------------------------
    def sections(self):
        data = [
            ("home", "Tanishuv", "las la-home",
             "Assalomu alaykum! Men <span>Murodbek Rashidov</span>", "",
             "Full Stack Python dasturchisiman va kiberxavfsizlikka qiziqaman. "
             "Django, DRF va SQL yordamida zamonaviy web ilovalar, REST API va "
             "Telegram botlar yarataman.",
             "Bosh", "las la-home", 1),
            ("about", "Men haqimda", "lar la-user",
             "Har bir loyiha — bu <span>hal qilingan muammo</span>", "",
             "", "Haqida", "lar la-user", 2),
            ("resume", "Rezyume", "las la-briefcase",
             "Ta'lim va <span>Tajriba</span>", "",
             "", "Rezyume", "las la-briefcase", 3),
            ("services", "Xizmatlar", "las la-stream",
             "Mening <span>yo'nalishlarim</span>", "",
             "", "Xizmatlar", "las la-stream", 4),
            ("skills", "Ko'nikmalar", "las la-shapes",
             "Texnik <span>ko'nikmalarim</span>", "",
             "", "Ko'nikma", "las la-shapes", 5),
            ("portfolio", "Portfolio", "las la-grip-vertical",
             "Tanlangan <span>loyihalar</span>", "",
             "", "Portfolio", "las la-grip-vertical", 6),
            ("blog", "Blog", "las la-feather-alt",
             "So'nggi <span>maqolalar</span>", "",
             "Dasturlash, backend va kiberxavfsizlik bo'yicha eslatma va tajribalarim.",
             "Blog", "las la-feather-alt", 6),
            ("testimonial", "Fikrlar", "lar la-comment",
             "Ular bilan <span>ishlaganman</span>", "",
             "Ishlagan va hamkorlik qilgan joylarim", "Fikrlar", "lar la-comment", 7),
            ("pricing", "Hamkorlik", "las la-handshake",
             "Hamkorlik <span>shartlari</span>", "",
             "Sizga mos variant topilmadimi? <a href=\"#contact\">Bog'laning</a> — "
             "individual shartlar tuzamiz.",
             "Narxlar", "las la-handshake", 8),
            ("contact", "Aloqa", "las la-envelope",
             "Keling, <span>birga ishlaymiz!</span>", "",
             "", "Aloqa", "las la-envelope", 9),
        ]
        for key, eyebrow, e_icon, title, hl, lead, nav, nav_icon, order in data:
            Section.objects.update_or_create(
                key=key,
                defaults=dict(
                    eyebrow=eyebrow, eyebrow_icon=e_icon, title=title,
                    title_highlight=hl, lead=lead, nav_label=nav,
                    nav_icon=nav_icon, order=order,
                ),
            )
        self.stdout.write("  · Bo'limlar (10 ta)")

    # ------------------------------------------------------------------
    def hero_stats(self):
        if HeroStat.objects.exists():
            return
        HeroStat.objects.create(value="3+", label="Yillik tajriba", order=1)
        HeroStat.objects.create(value="20+", label="Yakunlangan loyihalar", order=2)
        self.stdout.write("  · Hero faktlari")

    # ------------------------------------------------------------------
    def resume(self):
        if ResumeItem.objects.exists():
            return
        i1 = ResumeItem.objects.create(period="2024 — Hozirgi", order=1)
        ResumeLine.objects.create(item=i1, role="Backend dasturlash — Python, Django, DRF",
                                  organization="DevOps IT Center",
                                  url="https://devops-itcenter.uz", order=1)
        ResumeLine.objects.create(item=i1, role="Python bo'yicha mentor / o'qituvchi",
                                  organization="Najot Ta'lim",
                                  url="https://najottalim.uz/", order=2)
        i2 = ResumeItem.objects.create(period="2023 — 2024", order=2)
        ResumeLine.objects.create(item=i2, role="Full Stack dasturlash (web ilovalar, API)",
                                  organization="Carville", url="https://carville.uz", order=1)
        ResumeLine.objects.create(item=i2, role="IT Park hamkorlik dasturi ishtirokchisi",
                                  organization="IT Park Uzbekistan",
                                  url="https://www.it-park.uz/", order=2)
        i3 = ResumeItem.objects.create(period="2022 — 2023", order=3)
        ResumeLine.objects.create(item=i3, role="Peer-to-peer dasturlash ta'limi",
                                  organization="21-school (Ecole 42 Tashkent)",
                                  url="https://21-school.uz/", order=1)
        self.stdout.write("  · Rezyume (3 davr)")

    # ------------------------------------------------------------------
    def services(self):
        if Service.objects.exists():
            return
        Service.objects.create(
            icon_class="las la-server", title="Backend dasturlash",
            description="Django va DRF asosida mustahkam, kengaytiriladigan "
                        "backend tizimlar va REST API'lar.", order=1)
        Service.objects.create(
            icon_class="lab la-telegram-plane", title="Telegram botlar",
            description="Avtomatlashtirilgan, to'lov va CRM tizimlariga "
                        "integratsiyalashgan Telegram botlar.", order=2)
        Service.objects.create(
            icon_class="las la-shield-alt", title="Kiberxavfsizlik",
            description="Web ilovalar xavfsizligini tekshirish, zaifliklarni "
                        "aniqlash va bartaraf etish.", order=3)
        self.stdout.write("  · Xizmatlar (3 ta)")

    # ------------------------------------------------------------------
    def skills(self):
        if Skill.objects.exists():
            return
        rows = [
            ("Python", "lab la-python", 92),
            ("Django", "las la-server", 88),
            ("Django REST Framework", "las la-network-wired", 82),
            ("PostgreSQL / SQL", "las la-database", 80),
            ("JavaScript", "lab la-js", 70),
            ("HTML / CSS", "lab la-html5", 85),
            ("Linux", "lab la-linux", 75),
            ("Git", "lab la-git-alt", 80),
        ]
        for i, (name, icon, pct) in enumerate(rows, 1):
            Skill.objects.create(name=name, icon_class=icon, percent=pct, order=i)
        self.stdout.write("  · Ko'nikmalar (8 ta)")

    # ------------------------------------------------------------------
    def pricing(self):
        if PricingPlan.objects.exists():
            return
        p1 = PricingPlan.objects.create(
            name="Standart", note="Tayyor texnik topshiriq bo'lsa",
            price="Kelishuv", unit="asosida", cta_label="Bog'lanish",
            cta_url="#contact", order=1)
        for i, t in enumerate([
            "Backend / REST API ishlab chiqish",
            "Django, DRF, PostgreSQL",
            "Kod-review va texnik hujjat",
            "Ish kunlari, 2 hafta bepul qo'llab-quvvatlash",
        ], 1):
            PricingFeature.objects.create(plan=p1, text=t, order=i)

        p2 = PricingPlan.objects.create(
            name="To'liq loyiha", note="G'oyadan ishga tushirishgacha",
            price="Kelishuv", unit="asosida", is_featured=True,
            cta_label="Bog'lanish", cta_url="#contact", order=2)
        for i, t in enumerate([
            "Tahlil, arxitektura va ma'lumotlar bazasi",
            "Backend + integratsiyalar + deploy",
            "Telegram bot yoki admin panel",
            "1 oy qo'llab-quvvatlash",
            "Manba kodi to'liq siznikida",
        ], 1):
            PricingFeature.objects.create(plan=p2, text=t, order=i)
        self.stdout.write("  · Narx rejalari (2 ta)")

    # ------------------------------------------------------------------
    def projects(self):
        techs = {}
        for name in ["Python", "Django", "Django REST Framework", "PostgreSQL",
                     "aiogram", "Redis", "Bootstrap"]:
            techs[name] = Technology.objects.get_or_create(name=name)[0]

        rows = [
            ("Shaxsiy portfolio sayti", "portfolio1.jpg", Project.LAYOUT_FULL,
             ["Python", "Django", "Bootstrap"],
             "To'liq admin paneldan boshqariladigan, server tomonda render "
             "qilinadigan portfolio sayti.",
             "Har bir bo'lim, matn, rasm va ko'nikma admin paneldan tahrirlanadi. "
             "Django shablonlari, kontekst protsessorlar va singleton sozlamalar "
             "ishlatilgan."),
            ("E-commerce backend (REST API)", "portfolio2.jpg", Project.LAYOUT_HALF,
             ["Python", "Django", "Django REST Framework", "PostgreSQL"],
             "Onlayn do'kon uchun mahsulot, savat, buyurtma va to'lovlarni "
             "boshqaruvchi REST API.",
             "JWT autentifikatsiya, filtrlash, sahifalash va Swagger hujjati. "
             "PostgreSQL va Docker bilan ishga tushiriladi."),
            ("Buyurtma qabul qiluvchi Telegram bot", "portfolio3.jpg", Project.LAYOUT_HALF,
             ["Python", "aiogram", "PostgreSQL"],
             "Mijozdan buyurtma qabul qilib, admin guruhga yuboradigan va "
             "holatini kuzatadigan bot.",
             "FSM (holatlar mashinasi), inline tugmalar, admin panel va "
             "hisobotlar. Webhook rejimida ishlaydi."),
            ("URL qisqartiruvchi xizmat", "portfolio4.jpg", Project.LAYOUT_FULL,
             ["Python", "Django", "Redis"],
             "Uzun havolalarni qisqartiradigan, bosishlar statistikasi bilan "
             "xizmat.",
             "Redis keshlash, noyob kod generatsiyasi va statistika paneli. "
             "Yuqori yuklamaga chidamli."),
            ("Blog platformasi", "portfolio5.jpg", Project.LAYOUT_HALF,
             ["Python", "Django", "PostgreSQL"],
             "Kategoriyalar, qidiruv, ko'rishlar hisobi va markdown qo'llab-"
             "quvvatlashi bilan blog.",
             "SEO uchun optimallashtirilgan, RSS va sitemap bilan."),
        ]
        for i, (title, img, layout, tnames, desc, content) in enumerate(rows, 1):
            proj, created = Project.objects.get_or_create(
                title=title,
                defaults=dict(description=desc, content=content, layout=layout,
                              order=i, is_featured=True, is_published=True),
            )
            if created:
                name = media_copy(img, "projects")
                if name:
                    proj.image = name
                    proj.save(update_fields=["image"])
                proj.tech.set([techs[n] for n in tnames])
        self.stdout.write("  · Loyihalar (5 ta)")

    # ------------------------------------------------------------------
    def blog(self):
        if Blog.objects.exists():
            return
        bt = BlogType.objects.get_or_create(name="Backend")[0]
        sec = BlogType.objects.get_or_create(name="Kiberxavfsizlik")[0]

        Blog.objects.create(
            title="Django loyihasini to'liq admin paneldan boshqarish",
            type=bt,
            description="Sayt kontentini kod tegmasdan tahrirlash uchun modellar, "
                        "singleton sozlamalar va kontekst protsessorlar.",
            content=(
                "Ushbu portfolio saytining o'zi shu yondashuvda qurilgan — mijoz "
                "hech qanday HTML bilan ishlamasdan butun saytni yangilay oladi.\n\n"
                "## Asosiy g'oya\n\n"
                "Har bir sahifa bo'limi (`Section`) modeli **sarlavha**, **matn** va "
                "**ko'rinish**ni boshqaradi. `SiteSettings` esa brend, ranglar va SEO "
                "ma'lumotlarini saqlaydi.\n\n"
                "## Nima yutuq beradi\n\n"
                "- Kontent va kod bir-biridan ajratiladi\n"
                "- Har qanday matnni admin panel orqali o'zgartirish mumkin\n"
                "- Yangi bo'lim qo'shish uchun deploy shart emas\n\n"
                "> Kod — bir marta yoziladi, kontent — har kuni o'zgaradi."
            ),
        )
        Blog.objects.create(
            title="REST API xavfsizligi: 7 ta amaliy qoida",
            type=sec,
            description="Autentifikatsiya, rate-limiting, CORS, validatsiya va "
                        "boshqa muhim nuqtalar.",
            content=(
                "API yozganda eng ko'p uchraydigan xatolar va ularni Django/DRF "
                "vositalari bilan qanday yopish mumkinligini ko'rib chiqamiz.\n\n"
                "1. **Autentifikatsiya** — har bir yopiq endpoint `IsAuthenticated` "
                "bilan himoyalansin\n"
                "2. **Throttling** — `DEFAULT_THROTTLE_RATES` orqali so'rovlar cheklanadi\n"
                "3. **Validatsiya** — serializer darajasida qat'iy tekshiruv\n"
                "4. **IDOR** — obyektni foydalanuvchiga tegishliligini tekshirish\n"
                "5. **Xato xabarlari** — `DEBUG=False`, stack-trace ko'rsatilmasin\n"
                "6. **CORS** — faqat kerakli domenlarga ruxsat\n"
                "7. **HTTPS** — `SECURE_SSL_REDIRECT` va HSTS\n\n"
                "```python\n"
                "REST_FRAMEWORK = {\n"
                "    'DEFAULT_THROTTLE_RATES': {'anon': '30/min', 'user': '120/min'},\n"
                "}\n"
                "```\n"
            ),
        )
        self.stdout.write("  · Blog postlari (2 ta)")
