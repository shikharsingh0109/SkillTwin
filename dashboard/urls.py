from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('github/', views.github_insights, name='github_insights'),
    path('skill-gap/', views.skill_gap, name='skill_gap'),
    path('ai-roadmap/', views.ai_roadmap, name='ai_roadmap'),
]