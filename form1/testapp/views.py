from django.shortcuts import render
from testapp.forms import employeeform
# Create your views here.
def emp_view(request):
    form=employeeform()
    return render(request,'testapp/emp.html',{'form':form})