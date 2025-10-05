from django.contrib import admin
from .models import Car, Owner, Color

@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name",)
    list_filter = ("name",)

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "brand", "year", "color", "price")
    search_fields = ("name", "brand", "color")
    list_filter = ("brand", "year", "color")


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "phone", "email", "car")
    search_fields = ("first_name", "last_name", "passport_number")
    list_filter = ("car",)
