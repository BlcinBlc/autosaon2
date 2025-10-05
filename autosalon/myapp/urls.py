from django.urls import path
from .views import   CarListCreateAPIView, CarDetailAPIView, OwnerListCreateAPIView, OwnerDetailAPIView, ColorListCreateAPIView, ColorDetailAPIView

urlpatterns = [

    path("cars/", CarListCreateAPIView.as_view(), name='car-list'),
    path('cars/<int:pk>/', CarDetailAPIView.as_view(), name='car-detail'),
    path("owners/", OwnerListCreateAPIView.as_view(), name='owner-list'),
    path('owners/<int:pk>/', OwnerDetailAPIView.as_view(), name='owner-detail'),
    path('colors/', ColorListCreateAPIView.as_view(), name='color-list'),
    path('colors/<int:pk>/',  ColorDetailAPIView.as_view(), name='color-detail'),

]
