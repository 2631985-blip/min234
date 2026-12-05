from django.shortcuts import render
username ="minh"
# Create your views here.
from django.shortcuts import render
def home(request):
    
    return render(request,'tek/home.html',{'username':username })

def register (request):
    return render(request,'tek/register.html',{'username':username })

def about (request):
    return render(request,'tek/about.html',{'username':username })

def news (request):
    return render(request,'tek/news.html',{'username':username })


