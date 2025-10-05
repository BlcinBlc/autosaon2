from itertools import product

from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status
from sentry_sdk.integrations.beam import raise_exception


from rest_framework import generics, permissions
from .models import Car, Owner, Color
from .serializer import CarSerializer, OwnerSerializer, ColorSerializer


'''
GET
POST
PUT, PATCH
DELETE
'''

class ColorListCreateAPIView(generics.ListCreateAPIView):
    queryset = Color.objects.all()
    serializer_class = ColorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = self.queryset.all()
        return q

    def get_serializer_context(self):
        if self.request.user.is_staff:
            s = ColorSerializer
        else:
            s = self.serializer_class
        return {'serializer': s}


class ColorDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Color.objects.all()
    serializer_class = ColorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = self.queryset.all()
        return q

    def get_serializer_context(self):
        if self.request.user.is_staff:
            s = ColorSerializer
        else:
            s = self.serializer_class
        return {'serializer': s}



class OwnerListCreateAPIView(generics.ListCreateAPIView):
    queryset = Owner.objects.all()
    serializer_class = OwnerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return self.queryset.all()
        return self.queryset.filter(user=self.request.user)

    def get_serializer_context(self):
        if self.request.user.is_staff:
            s = OwnerSerializer
        else:
            s = self.serializer_class
        return {'serializer': s}


class OwnerDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Owner.objects.all()
    serializer_class = OwnerSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return self.queryset.all()
        return self.queryset.filter(user=self.request.user)

    def get_serializer_context(self):
        if self.request.user.is_staff:
            s = OwnerSerializer
        else:
            s = self.serializer_class
        return {'serializer': s}


class CarListCreateAPIView(generics.ListCreateAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = self.queryset.all()
        if not self.request.user.is_staff:
            q = q.filter(owner__user=self.request.user)
        return q

    def get_serializer_context(self):
        if self.request.user.is_staff:
            s = CarSerializer
        else:
            s = self.serializer_class
        return {'serializer': s}


class CarDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        q = self.queryset.all()
        if not self.request.user.is_staff:
            q = q.filter(owner__user=self.request.user)
        return q

    def get_serializer_context(self):
        if self.request.user.is_staff:
            s = CarSerializer
        else:
            s = self.serializer_class
        return {'serializer': s}
