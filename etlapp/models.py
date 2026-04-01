from django.db import models

# Source table (Extracted raw data)
class StudentRaw(models.Model):
    student_id = models.IntegerField()
    name = models.CharField(max_length=100, null=True, blank=True)
    course = models.CharField(max_length=50, null=True, blank=True)

# Target table (Transformed/Cleaned data)
class StudentClean(models.Model):
    student_id = models.IntegerField()
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)