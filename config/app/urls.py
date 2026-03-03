from django.urls import path
from .views import *


urlpatterns = [
    path("", home, name="home"),
    path("create_category/", create_category, name="category"),
    path("create_car/", create_car, name="car"),
    path('update_car/<int:pk>/', update_car, name='update_car'),
    path('delete_car/<int:pk>/', delete_car, name='delete_car'),
    path("car/<int:pk>/", car_detail, name='car_detail'),
    path('update_category/<int:pk>/', update_category, name='update_category'),
    path('delete_category/<int:pk>/', delete_category, name='delete_category'),
    path("category/<int:pk>/", category_detail, name='category_detail'),
]