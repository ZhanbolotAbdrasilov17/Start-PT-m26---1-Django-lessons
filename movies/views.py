from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Добро пожаловать в Cinema!")

def about(request):
    return HttpResponse("О нашем кинотеатре")

def movies_list(request):
    return HttpResponse("Каталог фильмов")

def movie_detail(request, movie_id):
    return HttpResponse(f"Фильм с ID: {movie_id}")

def movie_by_name(request, name):
    return HttpResponse(f"Название фильма: {name}")

def contacts(request):
    return HttpResponse("Наши контакты")
