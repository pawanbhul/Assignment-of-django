from django.shortcuts import render
from .models import Employee
# Create your views here.

def index(request):
    employees=Employee.objects.all()

    context={"employees":employees}
    return render(request, "index.html", context)

def file(request):
    students=["pawan","santosh","naresh","nirmal"]

    context={"students":students}
    return render(request, "file.html", context)