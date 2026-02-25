from django import forms
class empforms(forms.Form):
    name=forms.CharField()
    serialno=forms.IntegerField()
    salary=forms.IntegerField()