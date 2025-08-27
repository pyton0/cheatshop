from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('cheat/<int:pk>/', views.cheat_detail_view, name='cheat_detail'),
    path('cheat<int:pk>/buy/', views.payment_view, name='cheat_payment'),
    path('cheat/<int:pk>/orders/', views.create_order_view, name='create_orders'),
    path('my-orders/', views.my_orders_view, name='my_orders'),
]