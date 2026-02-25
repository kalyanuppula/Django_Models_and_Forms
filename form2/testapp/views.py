from django.shortcuts import render
from testapp.forms import empforms

# Create your views here.
def emp_view(request):
    form=empforms()
    return render(request, 'testapp/emp.html',{'form':form})