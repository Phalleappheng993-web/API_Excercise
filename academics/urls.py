# academics/urls.py

from django.urls import path
from .views import (SubjectListView, AssignmentListView, AssignmentCreateView, 
                    AssignmentDetailView, submit_assignment)

urlpatterns = [
    path('subjects/', SubjectListView.as_view(), name='subject-list'),
    path('assignments/', AssignmentListView.as_view(), name='assignment-list'),
    path('assignments/create/', AssignmentCreateView.as_view(), name='assignment-create'),
    path('assignments/<int:pk>/', AssignmentDetailView.as_view(), name='assignment-detail'),
    path('assignments/<int:pk>/submit/', submit_assignment, name='assignment-submit'),
]