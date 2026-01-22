from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse("<h1 style='color: red'>Welcome to the task management System</h1>")

def contact(request):
    return HttpResponse("this is contact page")

def show_task(request):
    return HttpResponse("This is show_task page")