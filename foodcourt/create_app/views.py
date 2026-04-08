from django.shortcuts import render, redirect
from .models import Order

def create(request):
    if request.method == "POST":
        Order.objects.create(
            customer_name=request.POST.get('customer_name'),
            table_number=request.POST.get('table_number'),
            food_item=request.POST.get('food_item'),
            quantity=request.POST.get('quantity'),
            price=request.POST.get('price'),
            status=request.POST.get('status'),
        )
        return redirect('food_create')

    return render(request, 'food_create.html')
