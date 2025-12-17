from rest_framework import serializers 
from employeeApp.models import Employee

class EmployeeSerialiser(serializers.ModelSerializer):
    id=serializers.IntegerField(read_only=True)
    class Meta:
        model=Employee
        fields="__all__"