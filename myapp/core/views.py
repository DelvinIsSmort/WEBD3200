from django.shortcuts import render
# Create your views here.
from django.http import HttpResponse
from django.contrib import admin
from django.urls import path
from myapp.core.views import hello

def hello(request):
    return HttpResponse("Hello from myapp!")


