from django.db import models
from django.contrib.auth.models import User


class AssessmentQuestion(models.Model):

    CATEGORY_CHOICES = [
        ('Technical', 'Technical'),
        ('Creative', 'Creative'),
        ('Business', 'Business'),
        ('Communication', 'Communication'),
        ('Analytical', 'Analytical'),
    ]

    # Question
    question_text = models.TextField()

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )

    # Four answer options
    option_a = models.CharField(max_length=255, default='Programming and coding')
    option_b = models.CharField(max_length=255, default='Designing and creativity')
    option_c = models.CharField(max_length=255, default='Business and management')
    option_d = models.CharField(max_length=255, default='Communication and teamwork')

    # Career category for each option
    option_a_category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        
        default='Technical'
    )

    option_b_category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Creative'
    )

    option_c_category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Business'
    )

    option_d_category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Communication'
    )

    def __str__(self):
        return self.question_text


class AssessmentAnswer(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    question = models.ForeignKey(
        AssessmentQuestion,
        on_delete=models.CASCADE
    )

    selected_option = models.CharField(max_length=1)

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.student.username