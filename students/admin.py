from django.contrib import admin

# Register your models here.
# students/admin.py

from django.contrib import admin
from .models import Student, Parent, AcademicHistory, Document

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'user', 'gender', 'enrollment_date')
    list_filter = ('gender', 'enrollment_date')
    search_fields = ('student_id', 'user__first_name', 'user__last_name')

@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):
    list_display = ('user', 'occupation')
    filter_horizontal = ('students',)

admin.site.register(AcademicHistory)
admin.site.register(Document)