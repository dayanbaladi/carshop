from django.urls import path
from . import views

app_name = 'listings'

urlpatterns = [
    path('', views.CarListView.as_view(), name='car_list'),
    path('cards/', views.car_list_cards, name='car_list_cards'),
    path('car/<int:pk>/', views.CarDetailView.as_view(), name='car_detail'),
    path('cart/', views.CartView.as_view(), name='cart'),
    path('add-to-cart/<int:pk>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),
    
   
]


