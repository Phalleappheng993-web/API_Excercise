from django.db import models

# Create your models here.
# attendance/models.py

from django.db import models
from students.models import Student
from academics.models import Class

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('P', 'Present'),
        ('A', 'Absent'),
        ('L', 'Late'),
        ('E', 'Excused'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    class_section = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES)
    remark = models.CharField(max_length=255, blank=True)

    class Meta:
        unique_together = ('student', 'class_section', 'date')

    def __str__(self):
        return f"{self.student} - {self.date} - {self.get_status_display()}"