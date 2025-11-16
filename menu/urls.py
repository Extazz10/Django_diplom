from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('favourite/toggle/<int:pk>/', views.toggle_favourite, name='toggle_favourite'),
    path('favourites/', views.favourites_list, name='favourites'),
    path('reservation/create/', views.reservation_create, name='reservation_create'),
]