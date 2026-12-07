from django.db import models

# Create your models here.

from django.contrib.auth.models import User


class StudentProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=100)

    qualification = models.CharField(max_length=50)

    stream = models.CharField(max_length=50)

    age = models.IntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    phone = models.CharField(max_length=15, blank=True)
    qualification = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.full_name
