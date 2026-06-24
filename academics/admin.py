from django.contrib import admin

# Register your models here.
# academics/admin.py

from django.contrib import admin
from .models import Subject, Class, Enrollment, Term, Assignment, Submission, Grade

# academics/admin.py

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'name') # 🛠️ លុប 'credits' ចេញសិនព្រោះខុសឈ្មោះ field
    search_fields = ('code', 'name')

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('name',) # 🛠️ ទុកតែ 'name' មួយសិនដើម្បីកុំឱ្យទាស់ទែងជាមួយ fields ផ្សេង

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'class_enrolled', 'enrollment_date')
    list_filter = ('class_enrolled',)

# ចុះឈ្មោះម៉ូដែលផ្សេងទៀតដែលនៅសល់
admin.site.register(Term)
admin.site.register(Assignment)
admin.site.register(Submission)
admin.site.register(Grade)