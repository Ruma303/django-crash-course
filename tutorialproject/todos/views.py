from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotAllowed

# Create your views here.
def hello_world_view(request):
  return HttpResponse('Hello World')

def hello_python_view(request):
  return HttpResponse('Hello Python')

def hello_html_view(request):
  return render(request, 'todos/hello.html')

def redirect_view(request):
  return redirect('hello_html') # nome della rotta

def submit_request(request):
  return render(request, 'todos/form.html')

def post_view(request):
  if request.method == 'POST':
    name = request.POST.get('name')
    age = request.POST.get('age')
    job = request.POST.get('job')
    return HttpResponse(f"You posted: {name}, {age} and {job}")
  else:
    # pass
    # # oppure lanciare errori es 405
    return HttpResponseNotAllowed(['POST'])
