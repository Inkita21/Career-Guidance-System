import os
import getpass
import django

database_url = getpass.getpass("Enter NEW Render DATABASE_URL: ")

os.environ["DATABASE_URL"] = database_url
os.environ["DJANGO_SETTINGS_MODULE"] = "career_project.settings"

django.setup()

from assessment.models import AssessmentQuestion, AssessmentAnswer
from django.contrib.auth.models import User

print("\n--- RENDER DATABASE CHECK ---")

print("Assessment Questions:", AssessmentQuestion.objects.count())
print("Assessment Answers:", AssessmentAnswer.objects.count())
print("Total Users:", User.objects.count())

for question in AssessmentQuestion.objects.all():
    print("\nQuestion:", question.question_text)
    print("Option A:", question.option_a)
    print("Option B:", question.option_b)
    print("Option C:", question.option_c)
    print("Option D:", question.option_d)

print("\nDatabase check completed!")