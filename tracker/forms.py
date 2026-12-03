from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import MentalLog

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={"class": "form-control"}))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")

class MentalLogForm(forms.ModelForm):
    class Meta:
        model = MentalLog
        fields = ["date", "mood_rating", "stress_level", "sleep_hours", "sleep_quality", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "mood_rating": forms.NumberInput(attrs={"min": 1, "max": 10, "class": "form-control"}),
            "stress_level": forms.NumberInput(attrs={"min": 1, "max": 10, "class": "form-control"}),
            "sleep_hours": forms.NumberInput(attrs={"min": 0, "max": 24, "step": 0.5, "class": "form-control"}),
            "sleep_quality": forms.Select(attrs={"class": "form-select"}),
            "notes": forms.Textarea(attrs={"rows": 3, "class": "form-control"}),
        }

    def clean_mood_rating(self):
        v = self.cleaned_data["mood_rating"]
        if v < 1 or v > 10:
            raise forms.ValidationError("Mood rating must be between 1 and 10.")
        return v

    def clean_stress_level(self):
        v = self.cleaned_data["stress_level"]
        if v < 1 or v > 10:
            raise forms.ValidationError("Stress level must be between 1 and 10.")
        return v

    def clean_sleep_hours(self):
        v = self.cleaned_data["sleep_hours"]
        if v < 0 or v > 24:
            raise forms.ValidationError("Sleep hours must be between 0 and 24.")
        return v
