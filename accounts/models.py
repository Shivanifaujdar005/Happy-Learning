from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (('student', 'Student'), ('instructor', 'Instructor'))
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    bio = models.TextField(blank=True)

    def is_instructor(self):
        return self.role == 'instructor'

    def is_student(self):
        return self.role == 'student'
