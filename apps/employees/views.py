from django.shortcuts import render
from apps.employees.models import Employees
# Create your views here.
def index(request):
    employees = Employees.objects.all()
    return render(request, "index.html", locals())