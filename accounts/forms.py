from django import forms
from django.contrib.auth.models import User
from .models import StudentProfile


class StudentRegistrationForm(forms.ModelForm):

    username = forms.CharField(max_length=150)

    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:
        model = StudentProfile
        fields = [
            'full_name',
            'qualification',
            'stream',
            'age'
        ]