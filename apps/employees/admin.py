from django.contrib import admin
from apps.employees.models import Employees 
# Register your models here.
@admin.register(Employees)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'position', 'salary', 'created_at']
