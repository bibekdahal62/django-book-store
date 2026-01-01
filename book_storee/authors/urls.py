from django.urls import path
from . import views


urlpatterns = [
     path('authors/', views.author_list, name="author_list"),
    path('add-author/', views.add_author, name="add_author"),
]