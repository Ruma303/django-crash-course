from django.urls import path
from . import views

urlpatterns = [
    path("hello", views.hello_world_view, name="hello_view"),
    path("", views.hello_python_view, name="hello_python"),
    path("hello/<str:name>", views.hello_user, name="hello_user"),
    path("mynum/<int:num>", views.hello_num, name="fav_num"), # solo interi
    path("search", views.hello_query, name="hello_query"), # query params
]
