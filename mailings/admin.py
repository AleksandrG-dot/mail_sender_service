from django.contrib import admin

from mailings.models import Recipient, Message, Mailing


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    """Класс настройки отображения модели получателей сообщений в админке."""
    list_display = ("email", "name", "comment")
    # search_fields = ("email", "name", "comment")


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    """Класс настройки отображения модели сообщений в админке."""
    search_fields = ("subject", "body")


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    """Класс настройки отображения рассылок в админке."""
    # list_filter = ("is_disabled", )
