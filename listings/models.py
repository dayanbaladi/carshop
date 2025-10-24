
from django.db import models
from django.urls import reverse

class Car(models.Model):
    make = models.CharField(max_length=100)      
    model = models.CharField(max_length=100)     
    price = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="cars/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.make} {self.model} - {self.price}"

    def get_absolute_url(self):
        return reverse("listings:car_detail", args=[self.pk])
