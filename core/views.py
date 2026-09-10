from django.contrib import messages
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import redirect
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView, View

from main_info.models import MainInfo
from career.models import Career
from social_links.models import SocialLink
from projects.models import Project
from blog.models import Blog
from portfolio.models import (
    HeroStat,
    ResumeItem,
    Service,
    Skill,
    Testimonial,
    PricingPlan,
    ContactMessage,
)


class HomeView(TemplateView):
    """Bosh sahifa — «Drake» uslubidagi bir sahifali portfolio."""

    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["main_info"] = MainInfo.objects.first()
        context["careers"] = Career.objects.all()
        context["hero_stats"] = HeroStat.objects.filter(is_visible=True)[:2]
        context["resume_items"] = (
            ResumeItem.objects.filter(is_visible=True).prefetch_related("lines")
        )
        context["services"] = Service.objects.filter(is_visible=True)
        context["skills"] = Skill.objects.filter(is_visible=True)
        context["testimonials"] = Testimonial.objects.filter(is_visible=True)
        context["pricing_plans"] = (
            PricingPlan.objects.filter(is_visible=True).prefetch_related("features")
        )
        context["projects"] = (
            Project.objects.filter(is_published=True, is_featured=True)
            .prefetch_related("tech")[:6]
        )
        blogs = Blog.objects.filter(is_published=True, is_featured=True).select_related("type")
        if not blogs:
            blogs = Blog.objects.filter(is_published=True).select_related("type")
        context["blogs"] = blogs[:3]
        return context


@method_decorator(require_POST, name="dispatch")
class ContactView(View):
    """Aloqa formasi — xabarni bazaga saqlaydi (AJAX yoki oddiy POST)."""

    def post(self, request, *args, **kwargs):
        data = request.POST
        full_name = (data.get("full_name") or "").strip()
        email = (data.get("email") or "").strip()

        if not full_name or not email:
            msg = "Iltimos, ism va e-mail maydonlarini to'ldiring."
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return HttpResponseBadRequest(msg)
            messages.error(request, msg)
            return redirect("/#contact")

        ContactMessage.objects.create(
            full_name=full_name,
            email=email,
            phone=(data.get("phone") or "").strip(),
            subject=(data.get("subject") or "").strip(),
            budget=(data.get("budget") or "").strip(),
            message=(data.get("message") or "").strip(),
            attachment=request.FILES.get("attachment"),
        )

        ok = "Xabaringiz muvaffaqiyatli yuborildi. Tez orada javob beraman!"
        if request.headers.get("x-requested-with") == "XMLHttpRequest":
            return HttpResponse(ok)
        messages.success(request, ok)
        return redirect("/#contact")
