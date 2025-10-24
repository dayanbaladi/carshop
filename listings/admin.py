

from django.contrib import admin   
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("make", "model", "price", "created_at")
    search_fields = ("make", "model")
