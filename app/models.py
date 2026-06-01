from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    dob=models.DateField()
    addr=models.CharField(max_length=200)
