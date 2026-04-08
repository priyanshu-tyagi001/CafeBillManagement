from django.shortcuts import render
from create_app.models import Order

def read(request):
    orders = Order.objects.all()
    return render(request, 'food_read.html', {'orders': orders})
