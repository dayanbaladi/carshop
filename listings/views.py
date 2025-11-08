from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .models import Car


# ------------------------------
# لیست و جزئیات خودروها
# ------------------------------

class CarListView(ListView):
    model = Car
    template_name = "listings/car_list.html"
    context_object_name = "cars"


class CarDetailView(DetailView):
    model = Car
    template_name = "listings/car_detail.html"
    context_object_name = "car"


# ------------------------------
# سبد خرید
# ------------------------------

@method_decorator(login_required, name='dispatch')
class CartView(View):
    def get(self, request):
        cart_session = request.session.get('cart', [])
        cart_items = []
        total_price = 0

        # جمع‌آوری ماشین‌ها از سبد خرید
        for item in cart_session:
            try:
                car = Car.objects.get(pk=item['pk'])
                quantity = item.get('quantity', 1)
                cart_items.append({
                    'car': car,
                    'quantity': quantity
                })
                total_price += car.price * quantity
            except Car.DoesNotExist:
                continue

        # حذف آیتم‌های نامعتبر از session
        valid_cart = [
            item for item in cart_session
            if Car.objects.filter(pk=item['pk']).exists()
        ]
        if len(valid_cart) != len(cart_session):
            request.session['cart'] = valid_cart
            request.session.modified = True

        # تعریف context به‌صورت امن
        context = {
            'cart': cart_items,
            'total_price': total_price
        }

        return render(request, 'listings/cart.html', context)


# ------------------------------
# افزودن و حذف از سبد خرید
# ------------------------------

@login_required
def add_to_cart(request, pk):
    car = get_object_or_404(Car, pk=pk)
    print("✅ add_to_cart called for:", car)
    cart_session = request.session.get('cart', [])
    found = False

    for item in cart_session:
        if item['pk'] == car.pk:
            item['quantity'] += 1
            found = True
            break

    if not found:
        cart_session.append({'pk': car.pk, 'quantity': 1})

    request.session['cart'] = cart_session
    request.session.modified = True
    print("🛒 Session now:", request.session['cart'])
    return redirect('listings:cart')


@login_required
def remove_from_cart(request, pk):
    cart_session = request.session.get('cart', [])
    new_cart = [item for item in cart_session if item['pk'] != pk]
    request.session['cart'] = new_cart
    request.session.modified = True
    return redirect('listings:cart')


# ------------------------------
# پرداخت و تسویه
# ------------------------------

@method_decorator(login_required, name='dispatch')
class CheckoutView(View):
    def get(self, request):
        request.session['cart'] = []
        request.session.modified = True
        return render(request, 'listings/thank_you.html')


# ------------------------------
# لیست کارت‌ها
# ------------------------------

def car_list_cards(request):
    cars = Car.objects.all()
    return render(request, 'listings/car_list_cards.html', {'cars': cars})


def car_list(request):
    cars = Car.objects.all()
    return render(request, 'listings/car_list.html', {'cars': cars})


def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'listings/car_detail.html', {'car': car})
