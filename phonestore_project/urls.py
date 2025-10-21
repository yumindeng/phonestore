from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # 首页 / Главная страница
    path('', views.home, name='home'),

    # 商品 / Товары
    path('products/', views.product_list, name='product_list'),

    # 客户 / Покупатели
    path('customers/', views.customer_list, name='customer_list'),

    # 订单 / Заказы
    path('orders/', views.order_list, name='order_list'),
]
