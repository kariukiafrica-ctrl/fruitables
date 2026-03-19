from django.urls import path
from . import views

urlpatterns = [
    path('', views.page, {'page_name': 'index'}, name='index'),
    path('search/', views.search, name='search'),
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('<path:page_name>/', views.page, name='page'),
]
