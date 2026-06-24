from django.shortcuts import get_object_or_404, render

# Create your views here.
# attendance/views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from academics.models import Class
from students.models import Student
from .models import Attendance
import datetime

def is_teacher(user):
    return hasattr(user, 'profile') and user.profile.user_type == 'teacher'

@login_required
@user_passes_test(is_teacher)
def take_attendance(request, class_id):
    class_obj = get_object_or_404(Class, pk=class_id)
    
    # Get all students enrolled in this class via Enrollment model
    from academics.models import Enrollment
    enrollments = Enrollment.objects.filter(class_enrolled=class_obj)
    students = [e.student for e in enrollments]
    
    # Default to today's date if not specified
    date_str = request.GET.get('date', str(datetime.date.today()))
    selected_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()

    if request.method == 'POST':
        for student in students:
            status_key = f"status_{student.id}"
            remark_key = f"remark_{student.id}"
            status = request.POST.get(status_key, 'P') # Default to Present if not selected
            remark = request.POST.get(remark_key, '')

            # Update or Create attendance record
            Attendance.objects.update_or_create(
                student=student,
                class_section=class_obj,
                date=selected_date,
                defaults={'status': status, 'remark': remark}
            )
        messages.success(request, f"Attendance saved successfully for {selected_date}!")
        return redirect('take-attendance', class_id=class_id)

    # Fetch existing records to pre-populate the form if available
    existing_attendance = Attendance.objects.filter(class_section=class_obj, date=selected_date)
    attendance_dict = {a.student_id: a.status for a in existing_attendance}
    remark_dict = {a.student_id: a.remark for a in existing_attendance}

    context = {
        'class_obj': class_obj,
        'students': students,
        'selected_date': selected_date,
        'attendance_dict': attendance_dict,
        'remark_dict': remark_dict,
    }
    return render(request, 'attendance/take_attendance.html', context)