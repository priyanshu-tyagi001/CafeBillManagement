from django.shortcuts import render, redirect
from create_app.models import Order

def update(request):
    orders = Order.objects.all()
    selected_order = None

    if request.method == "POST":
        order_id = request.POST.get('id')

        if 'select_order' in request.POST:
            selected_order = Order.objects.get(order_id=order_id)

        if 'update' in request.POST:
            order = Order.objects.get(order_id=order_id)
            order.status = request.POST.get('status')
            order.save()
            return redirect('food_update')

    return render(request, 'food_update.html', {
        'orders': orders,
        'selected_order': selected_order
    })
