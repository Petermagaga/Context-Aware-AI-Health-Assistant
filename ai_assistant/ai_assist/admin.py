from django.contrib import admin

from .models import HealthProfile

@admin.register(HealthProfile)
class HealthProfileAdmin(admin.ModelAdmin):
    list_display= (
        "user",
        "pregnancy_week",
        "updated_at",
    )



