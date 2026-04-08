from django.shortcuts import render, redirect
from create_app.models import Order

def home(request):
    return render(request, 'food_home.html')
