from django.db import models

from config.settings import MAILING_ATTEMPT_STATUSES, MAILING_STATUS_CHOICES
from users.models import User


class Recipient(models.Model):
    """Модель получателей рассылки."""

    email = models.EmailField(unique=True, verbose_name="e-mail", help_text="Введите e-mail получателя рассылки")
    name = models.CharField(
        max_length=200, verbose_name="Ф.И.О.", help_text="Введите Ф.И.О. получателя", null=True, blank=False
    )
    comment = models.TextField(
        verbose_name="Комментарий", help_text="Добавьте комментарий по получателю", null=True, blank=True
    )
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="recipients",
        verbose_name="Ответственный",
        help_text="Укажите ответственного за получателя",
        blank=False,
        null=True,
    )

    def __str__(self):
        return f"{self.email}, name: {self.name}"

    class Meta:
        verbose_name = "Получатель"
        verbose_name_plural = "Получатели"
        ordering = ["email"]


class Message(models.Model):
    """Модель сообщений."""

    subject = models.CharField(max_length=150, verbose_name="Тема письма", help_text="Введите тему письма")
    body = models.TextField(verbose_name="Текст письма", help_text="Введите текст письма")
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="messages",
        verbose_name="Ответственный",
        help_text="Укажите ответственного за сообщение",
        blank=False,
        null=True,
    )

    def __str__(self):
        return f"{self.subject}: {self.body[:50]}"

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"


class Mailing(models.Model):
    """Модель рассылок."""

    start_at = models.DateTimeField(
        verbose_name="Дата и время первой отправки",
        help_text="Выберите дату и время первой отправки",
        null=True,
        blank=True,
    )
    end_at = models.DateTimeField(
        verbose_name="дата и время окончания отправки",
        help_text="Выберите дату и время окончания отправки",
        null=True,
        blank=True,
    )
    status = models.CharField(
        max_length=8, choices=MAILING_STATUS_CHOICES, verbose_name="Статус", help_text="Выберите статус рассылки"
    )
    message = models.ForeignKey(
        Message, on_delete=models.PROTECT, verbose_name="Сообщение", help_text="Выберите сообщение"
    )
    recipients = models.ManyToManyField(
        Recipient, verbose_name="Получатели", help_text="Выберите получателей сообщений"
    )
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="mailings",
        verbose_name="Ответственный",
        help_text="Укажите ответственного за рассылку",
        blank=False,
        null=True,
    )
    is_disabled = models.BooleanField(default=False, verbose_name="отключена")  # в коде не использовал

    def __str__(self):
        return f"{self.start_at}-{self.end_at} {self.status} {self.message}"

    class Meta:
        verbose_name = "Рассылка"
        verbose_name_plural = "Рассылки"
        ordering = ["start_at", "end_at"]
        permissions = [
            ("can_disable_mailing", "может отключить рассылку"),
        ]


class MailingAttempt(models.Model):
    """Модель попыток рассылок."""

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время попытки")
    status = models.CharField(max_length=12, choices=MAILING_ATTEMPT_STATUSES, verbose_name="Статус")
    server_response = models.TextField(verbose_name="Ответ почтового сервера")
    mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE, related_name="attempts", verbose_name="Рассылка")

    def __str__(self):
        return f"{self.mailing}: {self.status}"

    class Meta:
        verbose_name = "Попытка рассылки"
        verbose_name_plural = "Попытки рассылки"
