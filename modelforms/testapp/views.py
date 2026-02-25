from django.shortcuts import render
from .models import student
# Create your views here.
def display(request):
    std=student.objects.all()
    my_dict={'std':std}

    return render(request, 'testapp/form.html',my_dict)
