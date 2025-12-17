from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from employeeApp.models import Employee
from employeeApp.serialiser import EmployeeSerialiser

# Create your views here.
class EmployeeViewSet(ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerialiser

    