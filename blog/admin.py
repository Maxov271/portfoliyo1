from django.contrib import admin
from .models import Blog, BlogType


@admin.register(BlogType)
class BlogTypeAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "type", "views", "is_published", "created_at"]
    list_editable = ["is_published"]
    list_filter = ["is_published", "type"]
    search_fields = ["title", "description", "content"]
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ["views"]
