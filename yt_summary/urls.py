from django.urls import path
from .views import home, get_summary


urlpatterns = [
    path('', home),
]
