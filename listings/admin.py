from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'model', 'price', 'info', 'photo_preview')

    def photo_preview(self, obj):
        if obj.photo:
            return f'<img src="{obj.photo.url}" width="100" height="60" style="object-fit:cover;" />'
        return "No image"
    photo_preview.allow_tags = True
    photo_preview.short_description = 'Photo'
