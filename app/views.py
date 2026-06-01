from django.shortcuts import render
from . models import Student
# Create your views here.
def home(request):
    a=Student.objects.all()
    return render(request,'index.html',{'a':a})
