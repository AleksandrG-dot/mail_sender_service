from django.contrib.auth.models import AbstractUser
from django.db import models
from django_countries.fields import CountryField


class User(AbstractUser):
    """Класс для создания пользователя."""

    username = models.CharField(
        max_length=50, verbose_name="Имя пользователя", help_text="Введите имя пользователя", null=True, blank=True
    )
    email = models.EmailField(unique=True, verbose_name="e-mail", help_text="Введите свой email")
    avatar = models.ImageField(
        upload_to="users/avatars/",
        verbose_name="фото",
        help_text="Загрузите фото",
        null=True,
        blank=True,
    )
    phone = models.CharField(
        max_length=20,
        verbose_name="Номер телефона",
        help_text="Введите номер телефона",
        null=True,
        blank=True,
    )
    country = CountryField(default="ru", blank_label="Выберите страну", null=True, blank=True)
    token = models.CharField(max_length=100, verbose_name="Token", null=True, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return f"e-mail: {self.email}  name: {self.username if self.username else '-'}"

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        permissions = [
            ("can_block_user", "может заблокировать пользователя"),
        ]
