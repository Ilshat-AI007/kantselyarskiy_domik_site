# файл: shop/models.py

from django.db import models


class Category(models.Model):
    name = models.CharField("Название категории", max_length=100)
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Категория",
    )
    name = models.CharField("Название товара", max_length=150)
    description = models.TextField("Описание", blank=True)
    price = models.DecimalField("Цена, ₽", max_digits=8, decimal_places=2)
    is_available = models.BooleanField("В наличии", default=True)

    image = models.ImageField(
        "Фотография",
        upload_to="products/",
        blank=True,
        null=True,
        help_text="Загрузите фото товара (необязательно)",
    )

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    """Сообщения, отправленные через форму обратной связи"""

    name = models.CharField("Имя", max_length=100)
    email = models.EmailField("E-mail")
    phone = models.CharField("Телефон", max_length=20, blank=True)
    subject = models.CharField("Тема", max_length=150, blank=True)
    message = models.TextField("Сообщение")
    created_at = models.DateTimeField("Дата отправки", auto_now_add=True)
    processed = models.BooleanField("Обработано", default=False)

    class Meta:
        verbose_name = "Сообщение с сайта"
        verbose_name_plural = "Сообщения с сайта"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.subject or 'без темы'}"