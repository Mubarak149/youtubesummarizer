from django.urls import path
from .views import home, get_summary, ask_question


urlpatterns = [
    path('', home),
    path('get-summary/', get_summary, name='get_summary'),
    path('ask-question/', ask_question, name='ask_question'),  # Add this line
]
