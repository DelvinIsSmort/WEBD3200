# Create your views here.
from django.shortcuts import render
def home(request):
    return render(request, "home.html", {"message": "Hello from myapp with PostgreSQL!"})