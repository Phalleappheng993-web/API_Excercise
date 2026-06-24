from django.db import models

# Create your models here.
# students/models.py

from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student')
    student_id = models.CharField(max_length=20, unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    enrollment_date = models.DateField()
    graduation_date = models.DateField(null=True, blank=True)
    emergency_contact = models.CharField(max_length=100)
    emergency_phone = models.CharField(max_length=15)
    medical_info = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.student_id})"

class Parent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='parent')
    students = models.ManyToManyField(Student, related_name='parents')
    occupation = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.get_full_name()
    
# students/models.py (Continued)

class AcademicHistory(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='academic_histories')
    institution = models.CharField(max_length=200)
    years_attended = models.CharField(max_length=50)
    qualifications = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student} - {self.institution}"

class Document(models.Model):
    DOCUMENT_TYPES = (
        ('birth_cert', 'Birth Certificate'),
        ('transcript', 'Transcript'),
        ('recommendation', 'Recommendation Letter'),
        ('medical', 'Medical Record'),
        ('other', 'Other'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='documents')
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPES)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='student_documents/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.title}"