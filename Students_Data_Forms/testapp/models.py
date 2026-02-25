from django.db import models

# Create your models here.
class Student(models.Model):
    Student_Name=models.CharField()
    Student_Class=models.IntegerField()
