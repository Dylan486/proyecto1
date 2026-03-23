from django.urls import path
from . import views

urlpatterns = [
    path('', views.customers, name='customers'),
    path('create-customer/', views.create_customer, name='create_customer'),
    path('edit-customer/<int:id>/', views.edit_customer, name='edit_customer'),
    path('delete-customer/<int:id>/', views.delete_customer, name='delete_customer'),

    path('orders/', views.orders, name='orders'),
    path('create-order/', views.create_order, name='create_order'),
    path('edit-order/<int:id>/', views.edit_order, name='edit_order'),
    path('delete-order/<int:id>/', views.delete_order, name='delete_order'),
]