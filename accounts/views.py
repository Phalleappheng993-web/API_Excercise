from django.shortcuts import render

# Create your views here.
# accounts/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your account has been updated!')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'accounts/profile.html', context)
# accounts/views.py (Continued)

from django.contrib.auth.decorators import login_required
from students.models import Student
from academics.models import Assignment, Class, Enrollment
from attendance.models import Attendance
from activities.models import Event

@login_required
def dashboard_view(request):
    user_type = request.user.profile.user_type
    context = {'user_type': user_type}
    
    # ទាញយកព្រឹត្តិការណ៍សាលាសម្រាប់បង្ហាញលើគ្រប់ Dashboards
    context['upcoming_events'] = Event.objects.all().order_by('start_time')[:5]

    if user_type in ['admin', 'staff']:
        context['total_students'] = Student.objects.count()
        context['total_classes'] = Class.objects.count()
        
    elif user_type == 'teacher':
        context['assignments'] = Assignment.objects.all().order_by('-id')[:5]
        
    elif user_type == 'student':
        if hasattr(request.user, 'student'):
            student = request.user.student
            context['my_submissions'] = student.submissions.all()
            context['my_attendance_present'] = Attendance.objects.filter(student=student, status='P').count()
            context['my_attendance_absent'] = Attendance.objects.filter(student=student, status='A').count()
            
    return render(request, 'dashboard.html', context)