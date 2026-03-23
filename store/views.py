from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, Order
from .forms import CustomerForm, OrderForm


def customers(request):
    customers = Customer.objects.all()
    form = CustomerForm()
    return render(request, 'store/customers.html', {
        'customers': customers,
        'form': form
    })


def create_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            print(form.errors)
    return redirect('customers')


def edit_customer(request, id):
    customer = get_object_or_404(Customer, id=id)
    form = CustomerForm(request.POST or None, instance=customer)

    if form.is_valid():
        form.save()
        return redirect('customers')

    return render(request, 'store/edit_customer.html', {'form': form})


def delete_customer(request, id):
    customer = get_object_or_404(Customer, id=id)
    customer.delete()
    return redirect('customers')


# 🔥 PEDIDOS
def orders(request):
    orders = Order.objects.all()
    form = OrderForm()
    return render(request, 'store/orders.html', {
        'orders': orders,
        'form': form
    })


def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            print("GUARDADO OK") 
        else:
            print(form.errors)   
    return redirect('orders')


def edit_order(request, id):
    order = get_object_or_404(Order, id=id)
    form = OrderForm(request.POST or None, instance=order)

    if form.is_valid():
        form.save()
        return redirect('orders')

    return render(request, 'store/edit_order.html', {'form': form})


def delete_order(request, id):
    order = get_object_or_404(Order, id=id)
    order.delete()
    return redirect('orders')