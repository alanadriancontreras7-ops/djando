from django.http import HttpResponse
from django.shortcuts import render

def dj_vista(request):
    return HttpResponse("<center><h1>bienvenido a tamalameque Django vista </h1>")

def dj_tamalameque(request):
    return render(request, 'index.html')