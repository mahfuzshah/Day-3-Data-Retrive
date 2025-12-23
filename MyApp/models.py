from django.db import models

class StudentModel(models.Model):
    Name=models.CharField(max_length=100,null=True)
    Email=models.CharField(max_length=150,null=True)
    Phone=models.CharField(max_length=20,null=True)
    Subject=models.CharField(max_length=100,null=True)

class TeacherModel(models.Model):
    Name=models.CharField(max_length=100,null=True)
    Email=models.CharField(max_length=150,null=True)
    Phone=models.CharField(max_length=20,null=True)
    Designation=models.CharField(max_length=200,null=True)
    Salary=models.IntegerField(null=True)

class EmployeeModel(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.CharField(max_length=100)
    Phone=models.CharField(max_length=20)
    Designation=models.CharField(max_length=100)
    Salary=models.CharField(max_length=100)