from django.views.generic import ListView, DetailView, TemplateView
from django.shortcuts import redirect, get_object_or_404,render
from django.urls import reverse
from .models import Car
from django.http import HttpResponseRedirect

class CarListView(ListView):
    model = Car
    template_name = "listings/car_list.html"
    context_object_name = "cars"
    paginate_by = 12

class CarDetailView(DetailView):
    model = Car
    template_name = "listings/car_detail.html"
    context_object_name = "car"

class CartView(TemplateView):
    template_name = "listings/cart.html"

def _get_cart(session):
    return session.setdefault("cart", {})

def add_to_cart(request, pk):
    car = get_object_or_404(Car, pk=pk)
    cart = _get_cart(request.session)
   
    cart_item = cart.get(str(car.pk), {"quantity": 0, "price": str(car.price), "make": car.make, "model": car.model})
    cart_item["quantity"] = cart_item.get("quantity", 0) + 1
    cart[str(car.pk)] = cart_item
    request.session.modified = True
    return HttpResponseRedirect(car.get_absolute_url())

def remove_from_cart(request, pk):
    cart = _get_cart(request.session)
    cart.pop(str(pk), None)
    request.session.modified = True
    return redirect(reverse("listings:cart"))

def car_list_cards(request):
    cars = Car.objects.all()
    return render(request, 'listings/car_list_cards.html', {'cars': cars})
