# students/urls.py

from django.urls import path
from .views import StudentListView, StudentDetailView, add_document

urlpatterns = [
    path('', StudentListView.as_view(), name='student-list'),
    path('<int:pk>/', StudentDetailView.as_view(), name='student-detail'),
    path('<int:pk>/add-document/', add_document, name='add-document'),
]