from django.shortcuts import render
from django.contrib.auth.decorators import login_required


def home(request):
    """Public home page with dashboard features"""
    context = {}
    return render(request, "dashboard/home.html", context)


@login_required
def dashboard(request):
    context = {}
    return render(request, "dashboard/dashboard.html", context)


def github_insights(request):
    # placeholder page — real GitHub OAuth/connect goes here
    return render(request, "dashboard/github_insights.html")


def skill_gap(request):
    # placeholder: will compute skill gaps from resume/profile
    return render(request, "dashboard/skill_gap.html")


def ai_roadmap(request):
    # placeholder: generate a simple roadmap later
    return render(request, "dashboard/ai_roadmap.html")