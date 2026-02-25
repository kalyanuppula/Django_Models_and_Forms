from django.shortcuts import render
from testapp.models import Student

from testapp.forms import StudentForm


# Create your views here.
def stu_view(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()  # commit=True is default, so just form.save()
            print('Record inserted into DB successfully.....')

    # Always create empty form for GET requests (moved outside POST)
    form = StudentForm()
    return render(request, "testapp/std.html", {'form': form})
