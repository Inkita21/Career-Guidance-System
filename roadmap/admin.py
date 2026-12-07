from django.contrib import admin

# Register your models here.

from .models import CareerRoadmap

@admin.register(CareerRoadmap)
class CareerRoadmapAdmin(admin.ModelAdmin):
    list_display = ('career_title', 'category', 'step_number', 'step_title', 'duration')
    list_filter = ('category', 'career_title')
    search_fields = ('career_title', 'step_title')
    ordering = ('career_title', 'step_number')