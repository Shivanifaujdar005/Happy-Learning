from django.db import models
from accounts.models import User

class Course(models.Model):
    title       = models.CharField(max_length=200)
    description = models.TextField()
    instructor  = models.ForeignKey(User, on_delete=models.CASCADE, related_name='courses_taught')
    thumbnail   = models.ImageField(upload_to='thumbnails/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def enrolled_count(self):
        return self.enrollments.count()

class Enrollment(models.Model):
    student   = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course    = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    progress  = models.IntegerField(default=0)  # 0-100 %

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.username} → {self.course.title}"

class Lesson(models.Model):
    course  = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title   = models.CharField(max_length=200)
    content = models.TextField()
    order   = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
