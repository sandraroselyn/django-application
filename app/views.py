from django.shortcuts import render,redirect
from . models import Student
# Create your views here.
def home(request):
    a=Student.objects.all()
    if request.method=="POST":
        username=request.POST.get("name")
        number=request.POST.get("age")
        db=request.POST.get("date")
        addr=request.POST.get("address")
        Student.objects.create(name=username,age=number,dob=db,addr=addr)
        return redirect('home')
    return render(request,'index.html',{'a':a})
