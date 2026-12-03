from django.db import models
from django.contrib.auth.models import User

class MentalLog(models.Model):
    SLEEP_QUALITY_CHOICES = [
        ("Poor", "Poor"),
        ("Fair", "Fair"),
        ("Good", "Good"),
        ("Excellent", "Excellent"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    mood_rating = models.PositiveSmallIntegerField()   # 1-10
    stress_level = models.PositiveSmallIntegerField()  # 1-10
    sleep_hours = models.DecimalField(max_digits=4, decimal_places=1)  # 0.0 - 24.0
    sleep_quality = models.CharField(max_length=10, choices=SLEEP_QUALITY_CHOICES)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "date")
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} - {self.date}"
