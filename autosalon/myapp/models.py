from django.db import models


class Color(models.Model):
    name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100, default="Unknow")
    year = models.IntegerField()
    color = models.ForeignKey(Color, on_delete=models.CASCADE, related_name="cars")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.name} ({self.year})"


class Owner(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="owners")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
