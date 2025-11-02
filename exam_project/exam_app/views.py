from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')

def films(request):
    films = {
        "avatar": 8.0,
        "Home alone": 9.0,
        "grinch": 6.6,
        "pets": 7.5
    }
    context = {'films': films}
    return render(request, 'films.html', context)