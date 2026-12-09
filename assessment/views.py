from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction

from .models import AssessmentQuestion, AssessmentAnswer
from roadmap.models import CareerRoadmap

import logging

logger = logging.getLogger(__name__)

@login_required(login_url='student_login')
def career_assessment(request):
    questions = AssessmentQuestion.objects.all()

    if request.method == 'POST':
        try:
            with transaction.atomic():

                for question in questions:
                    selected_option = request.POST.get(
                        f'question_{question.id}'
                    )

                    if selected_option in ['A', 'B', 'C', 'D']:

                        existing_answers = AssessmentAnswer.objects.filter(
                            student=request.user,
                            question=question
                        )

                        answer = existing_answers.order_by('-id').first()

                        if answer:
                            answer.selected_option = selected_option
                            answer.save()

                            # Remove duplicate answers
                            existing_answers.exclude(
                                id=answer.id
                            ).delete()

                        else:
                            AssessmentAnswer.objects.create(
                                student=request.user,
                                question=question,
                                selected_option=selected_option
                            )

            return redirect('assessment_result')

        except Exception:
            logger.exception("Assessment submission failed")
            raise

    return render(
        request,
        'assessment/career_assessment.html',
        {'questions': questions}
    )

@login_required(login_url='student_login')
def assessment_result(request):

    answers = AssessmentAnswer.objects.filter(
        student=request.user
    ).select_related('question')

    scores = {
        'Technical': 0,
        'Creative': 0,
        'Business': 0,
        'Communication': 0,
        'Analytical': 0,
    }

    for answer in answers:

        question = answer.question

        category_field = (
            'option_' + answer.selected_option.lower() + '_category'
        )

        category = getattr(question, category_field)

        if category in scores:
            scores[category] += 1

    recommendations = {
        'Technical': 'Software Developer, Python Developer, Web Developer',
        'Creative': 'Graphic Designer, UI/UX Designer, Content Creator',
        'Business': 'Business Analyst, Marketing Executive, Entrepreneur',
        'Communication': 'HR Executive, Teacher, Public Relations Executive',
        'Analytical': 'Data Analyst, Data Scientist, Research Analyst',
    }

    best_category = max(scores, key=scores.get)

    recommended_careers = recommendations[best_category]

    recommended_roadmaps = CareerRoadmap.objects.filter(
    category=best_category
).order_by(
    'career_title'
).values_list(
    'career_title',
    flat=True
).distinct()

    context = {
        'scores': scores,
        'best_category': best_category,
        'recommended_careers': recommended_careers,
        'recommended_roadmaps': recommended_roadmaps,
    }

    return render(
        request,
        'assessment/assessment_result.html',
        context
    )