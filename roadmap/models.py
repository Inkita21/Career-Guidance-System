from django.db import models

# Create your models here.

class CareerRoadmap(models.Model):

    CATEGORY_CHOICES = [
        ('Technical', 'Technical'),
        ('Creative', 'Creative'),
        ('Business', 'Business'),
        ('Communication', 'Communication'),
        ('Analytical', 'Analytical'),
    ]

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    career_title = models.CharField(max_length=200)

    step_number = models.PositiveIntegerField()

    step_title = models.CharField(max_length=200)

    description = models.TextField()

    duration = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.career_title} - Step {self.step_number}"

    class Meta:
        ordering = ['career_title', 'step_number']