from django.shortcuts import render
from django.http import HttpResponse #me traigo a funcion del repertorio de django

# Create your views here.
def inicio(request):
    return HttpResponse("Hola Mundo")