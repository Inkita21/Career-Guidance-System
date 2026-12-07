from django.shortcuts import render
from .models import CareerRoadmap


def roadmap_list(request):

    careers = CareerRoadmap.objects.values(
        'career_title', 'category'
    ).distinct().order_by('career_title')

    return render(request, 'roadmap/roadmap_list.html', {
        'careers': careers
    })


def roadmap_detail(request):

    career_title = request.GET.get('career', '')

    steps = CareerRoadmap.objects.filter(
        career_title=career_title
    ).order_by('step_number')

    return render(request, 'roadmap/roadmap_detail.html', {
        'steps': steps,
        'career_title': career_title
    })