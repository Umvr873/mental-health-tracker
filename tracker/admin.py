from django.contrib import admin
from .models import MentalLog

@admin.register(MentalLog)
class MentalLogAdmin(admin.ModelAdmin):
    list_display = ("user", "date", "mood_rating", "stress_level", "sleep_hours", "sleep_quality")
    list_filter = ("sleep_quality", "date")
    search_fields = ("user__username", "notes")
