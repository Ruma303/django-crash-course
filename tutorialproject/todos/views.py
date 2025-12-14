from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def hello_world_view(request):
  return HttpResponse('Hello World')

def hello_python_view(request):
  return HttpResponse('Hello Python')

def hello_user(request, name):
  return HttpResponse(f'Hello {name}')

def hello_num(request, num):
  return HttpResponse(f'Your favorite number is {num}')

def hello_query(request):
  # mysite.com/search?q=mykey
  return HttpResponse(f'Your query was {request.GET.get("q")}')