from django.shortcuts import render

# Create your views here.
# academics/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView
from .models import Subject, Class, Assignment, Submission, Grade, Term
from .forms import AssignmentForm, SubmissionForm, GradeForm

def is_teacher(user):
    return hasattr(user, 'profile') and user.profile.user_type == 'teacher'

class SubjectListView(LoginRequiredMixin, ListView):
    model = Subject
    template_name = 'academics/subject_list.html'
    context_object_name = 'subjects'

class AssignmentListView(LoginRequiredMixin, ListView):
    model = Assignment
    template_name = 'academics/assignment_list.html'
    context_object_name = 'assignments'

    def get_queryset(self):
        queryset = super().get_queryset()
        subject_id = self.request.GET.get('subject')
        if subject_id:
            queryset = queryset.filter(subject_id=subject_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['subjects'] = Subject.objects.all()
        return context

class AssignmentDetailView(LoginRequiredMixin, DetailView):
    model = Assignment
    template_name = 'academics/assignment_detail.html'
    context_object_name = 'assignment'

class AssignmentCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Assignment
    form_class = AssignmentForm
    template_name = 'academics/assignment_form.html'
    success_url = '/academics/assignments/'

    def test_func(self):
        return is_teacher(self.request.user)

@login_required
def submit_assignment(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    
    if not hasattr(request.user, 'student'):
        messages.error(request, "Only students can submit assignments.")
        return redirect('assignment-detail', pk=pk)
        
    student = request.user.student
    submission = Submission.objects.filter(assignment=assignment, student=student).first()
    is_edit = submission is not None

    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES, instance=submission)
        if form.is_valid():
            sub_obj = form.save(commit=False)
            sub_obj.assignment = assignment
            sub_obj.student = student
            sub_obj.save()
            messages.success(request, "Assignment submitted successfully!")
            return redirect('assignment-detail', pk=assignment.pk)
    else:
        form = SubmissionForm(instance=submission)

    return render(request, 'academics/submit_assignment.html', {
        'form': form,
        'assignment': assignment,
        'is_edit': is_edit
    })