from django.urls import path
from . import views

urlpatterns = [
    path('', include('config.gemini.urls')),
]
