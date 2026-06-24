from django.shortcuts import render

# Create your views here.
# students/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView
from .models import Student, Document
from .forms import DocumentForm

def is_staff(user):
    return hasattr(user, 'profile') and user.profile.user_type in ['admin', 'staff']

class StudentListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 10

    def test_func(self):
        return is_staff(self.request.user)

class StudentDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

    def test_func(self):
        user = self.request.user
        if is_staff(user):
            return True
        
        # Students can only view their own profile
        student_obj = self.get_object()
        if user.profile.user_type == 'student' and student_obj.user == user:
            return True
            
        # Parents can view their children's profiles
        if user.profile.user_type == 'parent' and hasattr(user, 'parent'):
            return student_obj in user.parent.students.all()
            
        return False

@login_required
@user_passes_test(is_staff)
def add_document(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            document = form.save(commit=False)
            document.student = student
            document.save()
            return redirect('student-detail', pk=student.pk)
    else:
        form = DocumentForm()
    return render(request, 'students/add_document.html', {'form': form, 'student': student})