# reports/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('student/<int:student_id>/transcript/pdf/', views.generate_transcript_pdf, name='generate-transcript-pdf'),
]