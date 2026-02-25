from django.contrib import admin
from testapp.models import Student
class StudentAdmin(admin.ModelAdmin):
    list_display = ('Student_Name','Student_Class')
# Register your models here.
admin.site.register(Student, StudentAdmin)
