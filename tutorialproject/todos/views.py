from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotAllowed

from .forms import PersonForm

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

def submit_django_form(request):
  form = PersonForm()
  return render(request, 'todos/django_form.html', { 'form': form })

def post_view(request):
  if request.method == 'POST':
    form = PersonForm(request.POST)
    if form.is_valid():
      name = form.cleaned_data['name']
      age = form.cleaned_data['age']
      job = form.cleaned_data['job']
      return HttpResponse(f"You posted: {name}, {age} and {job}")
  else:
    # pass
    # # oppure lanciare errori es 405
    return HttpResponseNotAllowed(['POST'])

def template_view(request):
  context = {
    "name": "Ruma",
    "age": 30,
    "skills": ["Python", "sql", "Docker", "Java"]
  }

  return render(request, 'todos/template_demo.html', context)