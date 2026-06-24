# attendance/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('class/<int:class_id>/take/', views.take_attendance, name='take-attendance'),
]