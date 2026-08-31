from django.contrib import admin
from django.utils.html import format_html

from .models import (
    SiteSettings,
    Section,
    HeroStat,
    ResumeItem,
    ResumeLine,
    Service,
    Skill,
    Testimonial,
    PricingPlan,
    PricingFeature,
    ContactMessage,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Brend", {"fields": ("brand_name", "logo", "designation")}),
        ("Aloqa ma'lumotlari", {
            "fields": ("email", "phone", "location", "copyright_text",
                       "hire_me_label", "hire_me_url", "cv_file")
        }),
        ("Ko'rinish", {
            "fields": ("primary_color", "show_color_switcher",
                       "background_video", "show_background_video", "favicon")
        }),
        ("SEO", {"fields": ("meta_title", "meta_description")}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ["get_key_display", "nav_label", "eyebrow", "is_visible", "show_in_nav", "order"]
    list_editable = ["is_visible", "show_in_nav", "order"]
    ordering = ["order"]

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroStat)
class HeroStatAdmin(admin.ModelAdmin):
    list_display = ["value", "label", "is_visible", "order"]
    list_editable = ["is_visible", "order"]
    ordering = ["order"]


class ResumeLineInline(admin.TabularInline):
    model = ResumeLine
    extra = 1


@admin.register(ResumeItem)
class ResumeItemAdmin(admin.ModelAdmin):
    list_display = ["period", "is_visible", "order"]
    list_editable = ["is_visible", "order"]
    inlines = [ResumeLineInline]
    ordering = ["order"]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ["title", "icon_class", "meta_label", "is_visible", "order"]
    list_editable = ["is_visible", "order"]
    ordering = ["order"]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ["name", "percent", "icon_class", "is_visible", "order"]
    list_editable = ["percent", "is_visible", "order"]
    ordering = ["order"]


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ["name", "role", "company", "is_visible", "order"]
    list_editable = ["is_visible", "order"]
    ordering = ["order"]


class PricingFeatureInline(admin.TabularInline):
    model = PricingFeature
    extra = 2


@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display = ["name", "price", "unit", "is_featured", "is_visible", "order"]
    list_editable = ["is_featured", "is_visible", "order"]
    inlines = [PricingFeatureInline]
    ordering = ["order"]


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ["full_name", "email", "subject", "is_read", "created_at"]
    list_filter = ["is_read", "created_at"]
    list_editable = ["is_read"]
    search_fields = ["full_name", "email", "subject", "message"]
    readonly_fields = ["full_name", "email", "phone", "subject", "budget",
                       "message", "attachment", "created_at"]

    def has_add_permission(self, request):
        return False
