from django.shortcuts import render
from .models import students
# Create your views here.

def display(request):
    std = students.objects.all()
    my_dict = {'std': std}
    return render(request,'testapp/modelform2.html',my_dict)
