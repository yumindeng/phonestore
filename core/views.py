from django.http import HttpResponse
from .models import Product, Customer, Order

# Главная страница / 首页
def home(request):
    return HttpResponse("欢迎来到手机售卖商店！ / Добро пожаловать в магазин телефонов!")

# Список товаров / 商品列表
def product_list(request):
    products = Product.objects.all()
    if not products:
        return HttpResponse("暂无商品 / Нет товаров")
    lines = [f"{p.brand} {p.model} - ¥{p.price}" for p in products]
    return HttpResponse("商品列表 / Список товаров:\n" + "\n".join(lines), content_type="text/plain; charset=utf-8")

# Список покупателей / 客户列表
def customer_list(request):
    customers = Customer.objects.all()
    if not customers:
        return HttpResponse("暂无客户 / Нет покупателей")
    lines = [f"{c.name} ({c.email})" for c in customers]
    return HttpResponse("客户列表 / Список покупателей:\n" + "\n".join(lines), content_type="text/plain; charset=utf-8")

# Список заказов / 订单列表
def order_list(request):
    orders = Order.objects.select_related("customer").all()
    if not orders:
        return HttpResponse("暂无订单 / Нет заказов")
    lines = [f"订单 #{o.id} / Заказ #{o.id} — {o.customer.name}" for o in orders]
    return HttpResponse("订单列表 / Список заказов:\n" + "\n".join(lines), content_type="text/plain; charset=utf-8")
