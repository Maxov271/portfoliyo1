from django.contrib import admin
from django.utils.html import format_html

from .models import Blog, BlogType


@admin.register(BlogType)
class BlogTypeAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "post_count"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name"]

    @admin.display(description="Postlar")
    def post_count(self, obj):
        return obj.blogs.count()


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ["title", "type", "is_published", "is_featured", "views", "created_at"]
    list_display_links = ["title"]
    list_editable = ["type", "is_published", "is_featured"]
    list_filter = ["is_published", "is_featured", "type", "created_at"]
    search_fields = ["title", "description", "content"]
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ["views", "created_at", "updated_at", "preview"]
    date_hierarchy = "created_at"
    save_on_top = True

    fieldsets = (
        (None, {"fields": ("title", "slug", "type", ("is_published", "is_featured"))}),
        ("Kontent", {"fields": ("image", "preview", "description", "content")}),
        ("Ma'lumot", {"fields": ("views", "created_at", "updated_at"),
                      "classes": ("collapse",)}),
    )

    @admin.display(description="Muqova")
    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height:160px;border-radius:8px">', obj.image.url
            )
        return "—"
