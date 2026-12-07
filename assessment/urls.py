from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.career_assessment, name='career_assessment'),
    path('result/', views.assessment_result, name='assessment_result'),
]
