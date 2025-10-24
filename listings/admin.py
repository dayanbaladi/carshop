from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'model', 'price', 'image', 'created_at')  # نمایش تمام فیلدهای اصلی
    list_editable = ('price', 'image')  # اگر بخوای امکان ویرایش مستقیم
    search_fields = ('make', 'model')   # جستجو در admin
    list_filter = ('make',)             # فیلتر بر اساس برند

