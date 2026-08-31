from django.contrib import admin
from .models import Project, Technology


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "is_published", "is_featured", "layout", "order", "created_at"]
    list_editable = ["is_published", "is_featured", "layout", "order"]
    list_filter = ["is_published", "is_featured", "tech"]
    search_fields = ["title", "description", "content"]
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ["tech"]
