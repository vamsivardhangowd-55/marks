from django.shortcuts import render,redirect
from .forms import AddMarksForm

# Create your views here.

def data(request):
    return render(request,'idl.html')

def addmarks(request):
    if request.method=="POST":
        u=AddMarksForm(request.POST)
        if u.is_valid():
            u.save()
            return redirect('/')
    u=AddMarksForm()
    return render(request,'add.html',{'kr':u})

