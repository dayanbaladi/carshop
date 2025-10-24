from django.db import models

class Make(models.Model):
    name = models.CharField(max_length=100, unique=True)  # برند
    def __str__(self):
        return self.name

class Car(models.Model):
    make = models.ForeignKey(Make, on_delete=models.CASCADE, related_name='cars')
    model = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.make.name} {self.model}"

class CarImage(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='cars/', default='cars/placeholder.png')

    def __str__(self):
        return f"{self.car} Image"

