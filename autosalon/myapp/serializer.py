from rest_framework import serializers
from .models import Car, Owner, Color

class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Color
        fields = '__all__'

class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = '__all__'


class CarSerializer(serializers.ModelSerializer):

    color = ColorSerializer(read_only=True)
    owner = OwnerSerializer(read_only=True)


    color_id = serializers.PrimaryKeyRelatedField(
        queryset=Color.objects.all(), source='color', write_only=True
    )
    owner_id = serializers.PrimaryKeyRelatedField(
        queryset=Owner.objects.all(), source='owner', write_only=True
    )

    class Meta:
        model = Car
        fields = [
            'id',
            'brand',
            'model',
            'year',
            'price',
            'color',
            'owner',
            'color_id',
            'owner_id',
        ]

