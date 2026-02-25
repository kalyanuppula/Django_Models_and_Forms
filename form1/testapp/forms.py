from django import forms

class employeeform(forms.Form):
    name=forms.CharField()
    empno=forms.IntegerField()
    esalary=forms.FloatField()
