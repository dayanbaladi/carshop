
from django.contrib import admin
from .models import Car, Make


@admin.register(Make)
class MakeAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)



@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'model', 'price_usd')
    search_fields = ('model',)
    list_filter = ('make',)

    
    def price_usd(self, obj):
        return f"${obj.price:,.2f}"  # مثال: $12,345.67
    price_usd.short_description = 'Price'

    
    fieldsets = (
        (None, {
            'fields': ('make', 'model', 'price')
        }),
    )
