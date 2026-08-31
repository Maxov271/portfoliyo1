from django.contrib import admin
from .models import MainInfo


@admin.register(MainInfo)
class MainInfoAdmin(admin.ModelAdmin):
    list_display = ["name"]

    def has_add_permission(self, request):
        # Faqat bitta MainInfo yozuvi bo'lishi kerak (singleton)
        return not MainInfo.objects.exists()
