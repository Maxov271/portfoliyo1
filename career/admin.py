from django.contrib import admin
from .models import Career


@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "order", "created_at"]
    list_editable = ["order"]
    ordering = ["order"]
