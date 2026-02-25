from django.db import models

# Create your models here.
class employee(models.Model):
    empname=models.CharField(max_length=100)
    empno=models.IntegerField()
    empsalary=models.FloatField()
    empemail=models.EmailField()