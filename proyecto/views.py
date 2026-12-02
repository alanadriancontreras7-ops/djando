from django.http import HttpResponse
from django.shortcuts import render

from navidad.models import PublicacionNavidad

def index(request):
    publicaciones = PublicacionNavidad.objects.all()
    return render(request, 'index.html', {'publicaciones': publicaciones})


def dj_vista(request):
    return HttpResponse("<center><h1> la navidad lo mas hermoso Django vista </h1>")

def dj_tamalameque(request):
    return render(request, 'index.html')