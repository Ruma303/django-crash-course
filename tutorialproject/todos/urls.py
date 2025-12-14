from django.urls import path
from . import views

urlpatterns = [
    path("hello", views.hello_world_view, name="hello_view"),
    path("", views.hello_python_view, name="hello_python"),
    path("html", views.hello_html_view, name="hello_html"),
    path('redirect', views.redirect_view, name="redirect_view"),
    path('form', views.submit_request, name="form_request"),
    path('django_form', views.submit_django_form, name="django_request"),
    path('submitted_form', views.post_view, name="form_view"),
    path('template', views.template_view, name="template_view")
]