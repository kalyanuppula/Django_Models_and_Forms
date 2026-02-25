from django.contrib import admin
from .models import Employee
# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['name','salary','company','location']
admin.site.register(Employee,EmployeeAdmin)