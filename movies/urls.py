from django.urls import path
from . import views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('movies/', views.movies_list, name='movies'),
    path('movies/<int:movie_id>/', views.movie_detail),
    path('film/<str:name>/', views.movie_by_name),
    path('contacts/', views.contacts, name='contacts'),
]