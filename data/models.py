from django.db import models

# Create your models here.

class Marks(models.Model):
    student_id=models.CharField(max_length=15)
    subject1=models.IntegerField(default=0)
    subject2=models.IntegerField(default=0)
    subject3=models.IntegerField(default=0)