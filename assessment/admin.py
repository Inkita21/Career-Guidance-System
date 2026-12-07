from django.contrib import admin

# Register your models here.

from .models import AssessmentQuestion, AssessmentAnswer

admin.site.register(AssessmentQuestion)
admin.site.register(AssessmentAnswer)