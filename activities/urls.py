# activities/urls.py

from django.urls import path
from .views import EventListView, ActivityListView, join_activity

urlpatterns = [
    path('events/', EventListView.as_view(), name='event-list'),
    path('clubs/', ActivityListView.as_view(), name='activity-list'),
    path('clubs/<int:pk>/join/', join_activity, name='join-activity'),
]