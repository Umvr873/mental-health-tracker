from datetime import timedelta
import json
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.db.models import Avg

from .models import MentalLog
from .forms import MentalLogForm, RegisterForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "tracker/register.html", {"form": form})


@login_required
def dashboard(request):
    # Use the user's latest log date as the end date so charts still work
    # even if the user entered future dates.
    latest = MentalLog.objects.filter(user=request.user).order_by("-date").first()
    end_date = latest.date if latest else timezone.localdate()
    start_date = end_date - timedelta(days=6)

    # Build a 7-day window (even if some days have no logs)
    days = [start_date + timedelta(days=i) for i in range(7)]
    logs_by_date = {
        log.date: log
        for log in MentalLog.objects.filter(user=request.user, date__range=[start_date, end_date])
    }

    labels = [d.strftime("%a %d") for d in days]
    mood_data = []
    stress_data = []
    sleep_data = []

    for d in days:
        log = logs_by_date.get(d)
        mood_data.append(log.mood_rating if log else None)
        stress_data.append(log.stress_level if log else None)
        sleep_data.append(float(log.sleep_hours) if log else None)

    # Text summary (averages)
    summary_qs = MentalLog.objects.filter(user=request.user, date__range=[start_date, end_date])
    summary = summary_qs.aggregate(
        avg_mood=Avg("mood_rating"),
        avg_stress=Avg("stress_level"),
        avg_sleep=Avg("sleep_hours"),
    )

    # Simple insight text (rule-based)
    insight_parts = []
    if summary["avg_sleep"] is not None and float(summary["avg_sleep"]) < 6:
        insight_parts.append("Your average sleep is below 6 hours in this period. Try aiming for more consistent rest.")
    if summary["avg_stress"] is not None and float(summary["avg_stress"]) >= 7:
        insight_parts.append("Your stress level is high on average. Consider short breaks, breathing exercises, or reducing workload.")
    if not insight_parts:
        insight_parts.append("Keep tracking daily to see clearer patterns between mood, stress, and sleep.")

    context = {
        # Convert to JSON so Python None becomes JavaScript null (Chart.js-friendly)
        "labels": json.dumps(labels),
        "mood_data": json.dumps(mood_data),
        "stress_data": json.dumps(stress_data),
        "sleep_data": json.dumps(sleep_data),
        "summary": summary,
        "insight": " ".join(insight_parts),
    }
    return render(request, "tracker/dashboard.html", context)


@login_required
def log_list(request):
    logs = MentalLog.objects.filter(user=request.user)
    return render(request, "tracker/history.html", {"logs": logs})


@login_required
def log_create(request):
    today = timezone.localdate()
    if request.method == "POST":
        form = MentalLogForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            # overwrite if log exists for same date (simple UX)
            obj, created = MentalLog.objects.update_or_create(
                user=request.user,
                date=data["date"],
                defaults={
                    "mood_rating": data["mood_rating"],
                    "stress_level": data["stress_level"],
                    "sleep_hours": data["sleep_hours"],
                    "sleep_quality": data["sleep_quality"],
                    "notes": data["notes"],
                },
            )
            messages.success(request, "Saved your daily check-in." if created else "Updated your check-in for that date.")
            return redirect("history")
    else:
        form = MentalLogForm(initial={"date": today})
    return render(request, "tracker/log_form.html", {"form": form, "title": "Add Daily Check-in"})


@login_required
def log_edit(request, pk):
    log = get_object_or_404(MentalLog, pk=pk, user=request.user)
    if request.method == "POST":
        form = MentalLogForm(request.POST, instance=log)
        if form.is_valid():
            form.save()
            messages.success(request, "Updated your check-in.")
            return redirect("history")
    else:
        form = MentalLogForm(instance=log)
    return render(request, "tracker/log_form.html", {"form": form, "title": "Edit Check-in"})


@login_required
def log_delete(request, pk):
    log = get_object_or_404(MentalLog, pk=pk, user=request.user)
    if request.method == "POST":
        log.delete()
        messages.success(request, "Deleted the check-in.")
        return redirect("history")
    return render(request, "tracker/confirm_delete.html", {"log": log})