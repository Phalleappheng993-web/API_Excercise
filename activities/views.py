from django.shortcuts import render

# Create your views here.
# activities/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from .models import Event, Activity

class EventListView(ListView):
    model = Event
    template_name = 'activities/event_list.html'
    context_object_name = 'events'
    ordering = ['start_time']

class ActivityListView(ListView):
    model = Activity
    template_name = 'activities/activity_list.html'
    context_object_name = 'activities'

@login_required
def join_activity(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    
    if not hasattr(request.user, 'student'):
        messages.error(request, "Only students can join extracurricular activities.")
        return redirect('activity-list')
        
    student = request.user.student

    if student in activity.participants.all():
        # បើសិនជាសិស្សបានចូលរួមរួចហើយ គឺចាកចេញវិញ (Leave)
        activity.participants.remove(student)
        messages.success(request, f"You have left {activity.name}.")
    else:
        # បើសិនជាមិនទាន់ចូលរួម ហើយក្លឹបមិនទាន់ពេញ
        if activity.participants.count() < activity.max_participants:
            activity.participants.add(student)
            messages.success(request, f"You successfully joined {activity.name}!")
        else:
            messages.error(request, f"Sorry, {activity.name} is already full.")
            
    return redirect('activity-list')