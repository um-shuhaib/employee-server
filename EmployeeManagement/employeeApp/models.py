from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    designation=models.CharField(max_length=200)
    salery=models.PositiveIntegerField()

    def __str__(self):
        return self.name     