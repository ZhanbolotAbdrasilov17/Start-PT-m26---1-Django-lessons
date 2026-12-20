from django.shortcuts import render
from django.http import HttpResponse, Http404

MOVIES = [
    {
        'id': 1,
        'title': 'Интерстеллар',
        'year': 2014,
        'genre': 'Фантастика',
        'rating': 8.7,
    },
    {
        'id': 2,
        'title': 'Темный рыцарь',
        'year': 2008,
        'genre': 'Боевик',
        'rating': 9.0,
    },
    {
        'id': 3,
        'title': 'Начало',
        'year': 2010,
        'genre': 'Фантастика',
        'rating': 8.8,
    },
    {
        'id': 4,
        'title': 'Гладиатор',
        'year': 2000,
        'genre': 'Драма',
        'rating': 8.5,
    },
    {
        'id': 5,
        'title': 'Один дома',
        'year': 1990,
        'genre': 'Комедия',
        'rating': 7.7,
    },
    {
        'id': 6,
        'title': 'Мстители',
        'year': 2012,
        'genre': 'Фантастика',
        'rating': 9.7,
    }
]

def home(request):
    context = {
        'title': 'Cinema',
        'total_movies': len(MOVIES),
    }

    return render(request, 'movies/home.html', context)

def about(request):
    return HttpResponse("О нашем кинотеатре")

def movies_list(request):
    context = {
        'movies': MOVIES
    }

    return render(request, 'movies/movies_list.html', context)

def movie_detail(request, movie_id):
    movie = next(
        (m for m in MOVIES if m['id'] == movie_id),
        None
    )

    if movie is None:
        raise Http404("Фильм не найден")

    context = {
        'movie': movie,
    }

    return render(request, 'movies/movies_detail.html', context)

def movie_by_name(request, name):
    return HttpResponse(f"Название фильма: {name}")

def contacts(request):
    return HttpResponse("Наши контакты")
