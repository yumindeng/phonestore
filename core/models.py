from django.db import models

# Покупатель / 客户
class Customer(models.Model):
    name = models.CharField(max_length=100, verbose_name="姓名 / Имя")
    email = models.EmailField(unique=True, verbose_name="邮箱 / Электронная почта")
    phone = models.CharField(max_length=20, blank=True, verbose_name="电话 / Телефон")

    def __str__(self):
        return self.name

# Товар / 商品
class Product(models.Model):
    brand = models.CharField(max_length=50, verbose_name="品牌 / Бренд")
    model = models.CharField(max_length=50, verbose_name="型号 / Модель")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="价格 / Цена")
    stock = models.PositiveIntegerField(default=0, verbose_name="库存 / Остаток")

    def __str__(self):
        return f"{self.brand} {self.model}"

# Заказ / 订单
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="orders", verbose_name="客户 / Покупатель")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间 / Дата создания")
    products = models.ManyToManyField(Product, through='OrderItem', related_name='orders')

    def __str__(self):
        return f"订单 #{self.id} / Заказ #{self.id}"

# OrderItem (技术性连接表)
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1, verbose_name="数量 / Кол-во")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="单价 / Цена за единицу")

    def line_total(self):
        return self.quantity * self.unit_price
