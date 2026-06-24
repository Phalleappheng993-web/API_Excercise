from django.db import models

# Create your models here.
# activities/models.py

from django.db import models
from django.contrib.auth.models import User
from students.models import Student

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    location = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.title

class Activity(models.Model):
    name = models.CharField(max_length=200)  # e.g., "Football Club", "Chess Club"
    description = models.TextField()
    mentor_name = models.CharField(max_length=100) # ឈ្មោះគ្រូដឹកនាំសកម្មភាព
    participants = models.ManyToManyField(Student, related_name='clubs', blank=True)
    max_participants = models.IntegerField(default=30)

    def __str__(self):
        return self.name