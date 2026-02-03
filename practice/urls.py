from django.urls import path
from . import views

urlpatterns = [
    path('', views.practice_sentence, name='practice_sentence'),
]
