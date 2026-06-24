from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

import pandas as pd
import os
import json   # ✅ MISSING IMPORT (FIXED)

# ML prediction
from .ml.predict import predict_sentiment


# =========================
# AUTH VIEWS
# =========================

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )
        if user:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid credentials")
    return render(request, "login.html")


def register_view(request):
    if request.method == "POST":
        if request.POST["password1"] != request.POST["password2"]:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        User.objects.create_user(
            username=request.POST["username"],
            email=request.POST["email"],
            password=request.POST["password1"]
        )
        messages.success(request, "Registration successful")
        return redirect("login")

    return render(request, "register.html")


def logout_view(request):
    logout(request)
    return redirect("login")


# =========================
# MAIN PAGES
# =========================

@login_required
def dashboard(request):
    return render(request, "dashboard.html")


@login_required
def analyze_single(request):
    result = None
    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            result = predict_sentiment(text)
    return render(request, "analyze_single.html", {"result": result})


@login_required
def analyze_batch(request):
    table = None
    chart_data = None

    if request.method == "POST" and request.FILES.get("file"):
        file = request.FILES["file"]
        fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, "uploads"))
        filename = fs.save(file.name, file)
        filepath = fs.path(filename)

        df = pd.read_csv(filepath)
        df["sentiment"] = df["review"].apply(predict_sentiment)

        counts = df["sentiment"].value_counts().to_dict()
        chart_data = {
            "positive": counts.get("Positive", 0),
            "negative": counts.get("Negative", 0),
            "neutral": counts.get("Neutral", 0),
        }

        table = df.to_html(classes="table table-dark table-striped")

    return render(request, "analyze_batch.html", {
        "table": table,
        "chart_data": chart_data
    })


@login_required
def realtime_view(request):
    return render(request, "realtime.html")


# =========================
# REAL-TIME API (🔥 FIXED)
# =========================

@csrf_exempt
def realtime_predict_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            text = data.get("text", "").strip()

            if not text:
                return JsonResponse({"sentiment": "Neutral"})

            sentiment = predict_sentiment(text)
            return JsonResponse({"sentiment": sentiment})

        except Exception as e:
            print("REALTIME API ERROR:", e)
            return JsonResponse({"sentiment": "Error"}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)
