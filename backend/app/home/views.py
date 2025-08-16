from django.shortcuts import HttpResponse


def home_view(request):
    return HttpResponse("<h2>Hello world con Django 5.2!</h2>")
