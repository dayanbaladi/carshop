from django.urls import path
from . import views

app_name = "listings"

urlpatterns = [
    path("", views.CarListView.as_view(), name="car_list"),
    path("car/<int:pk>/", views.CarDetailView.as_view(), name="car_detail"),
    path("cart/", views.CartView.as_view(), name="cart"),
    path("cart/add/<int:pk>/", views.add_to_cart, name="cart_add"),
    path("cart/remove/<int:pk>/", views.remove_from_cart, name="cart_remove"),
    path('cars/cards/', views.car_list_cards, name='car_list_cards'),
]
