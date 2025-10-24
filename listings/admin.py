from django.contrib import admin
from .models import Make, Car, CarImage

@admin.register(Make)
class MakeAdmin(admin.ModelAdmin):
    list_display = ('name',)

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 1  # تعداد عکس‌های پیش‌فرض که در فرم نمایش داده شود

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'model', 'price', 'created_at')
    list_filter = ('make',)
    search_fields = ('make__name', 'model')
    inlines = [CarImageInline]  # نمایش تصاویر در فرم Car


