from django.shortcuts import render, redirect
from testapp.forms import Studentform
from testapp.models import Student
# Create your views here.

def display(request):
    if request.method=="POST":
        form=Studentform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')
    form = Studentform()
    my_dict={'form':form}
    return render(request,'testapp/forms.html',my_dict)

def list_data(request):
    s=Student.objects.all()
    return render(request,'testapp/list.html',{'s':s})
