from django.db import models

class Student(models.Model):
    student_no = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.student_no} - {self.full_name}"