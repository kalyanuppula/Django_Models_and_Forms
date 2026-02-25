from django.db import models

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=90)
    age=models.IntegerField()
    rollno=models.IntegerField()
    marks=models.IntegerField()
