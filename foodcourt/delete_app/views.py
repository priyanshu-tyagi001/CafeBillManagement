from django.shortcuts import render, redirect
from create_app.models import Order

def delete(request):
    orders = Order.objects.all()
    selected_order = None

    if request.method == "POST":
        order_id = request.POST.get('id')

        if 'select_order' in request.POST:
            selected_order = Order.objects.get(order_id=order_id)

        if 'delete' in request.POST:
            Order.objects.get(order_id=order_id).delete()
            return redirect('food_delete')

    return render(request, 'food_delete.html', {
        'orders': orders,
        'selected_order': selected_order
    })
