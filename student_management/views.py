from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def fees_view(request):
    return render(request,'fees_view.html')


def contact(request):
    return render(request,'contact.html')

def  register(request):
    return render(request,'register.html')