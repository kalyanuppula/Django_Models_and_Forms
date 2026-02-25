from django.shortcuts import render
from .models import people
# Create your views here.
def display(request):
    pep=people.objects.all()
    my_dict={'pep':pep}
    return render(request,'testapp/modelform3.html',my_dict)