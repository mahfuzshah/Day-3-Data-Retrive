from django.shortcuts import render
from MyApp.models import *

def Dashboard(request):
    return render(request, "dashboard.html")


def Student(request):
    data=StudentModel.objects.all()
    context={
        "students":data
    }
    return render(request, "student.html", context)


def Teacher(request):
    data=TeacherModel.objects.all()
    context={
        "teachers":data
    }
    return render(request, "teacher.html", context)


def Employee(request):
    data=EmployeeModel.objects.all()
    context={
        "employees":data
    }
    return render(request, "employee.html", context)


