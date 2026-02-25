from django.shortcuts import render
from testapp.models import Employee
from testapp.forms import EmployeeForm
# Create your views here.

def emplyee_view(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            print('Record inserted into DB successfully.....')
    form = EmployeeForm()
    return render(request, 'testapp/emp.html', {'form': form})