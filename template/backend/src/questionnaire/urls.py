from django.urls import path

from questionnaire.views import *

urlpatterns = [
    path('answer', Questionnaire.as_view()),
    path('file', QuestionnairePaper.as_view())
]
