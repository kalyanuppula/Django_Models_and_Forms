from django.db import models
from django import forms
# Create your models here.

class Student(models.Model):
    name=models.CharField(max_length=100)
    s_class=models.IntegerField()
    marks=models.FloatField()
