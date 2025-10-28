from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, TemplateView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Car, Cart
class CarListView(ListView):
    model = Car
    template_name = "listings/car_list.html"
    context_object_name = "cars"


class CarDetailView(DetailView):
    model = Car
    template_name = "listings/car_detail.html"
    context_object_name = "car"


class CartView(LoginRequiredMixin, TemplateView):
    template_name = "listings/cart.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        context['cart'] = cart
        return context


@login_required
def add_to_cart(request, pk):
    car = get_object_or_404(Car, pk=pk)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart.items.add(car)
    return redirect('listings:cart')


@login_required
def remove_from_cart(request, pk):
    car = get_object_or_404(Car, pk=pk)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart.items.remove(car)
    return redirect('listings:cart')


def car_list_cards(request):
    cars = Car.objects.all()
    return render(request, 'listings/car_list_cards.html', {'cars': cars})

