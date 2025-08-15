from django import forms
from django.forms import ValidationError, BooleanField

from .models import Mailing, Message, Recipient

class StyleFormMixin:
    """Миксин для стилизации формы."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs['class']="form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"
                if field.help_text:
                    field.widget.attrs["placeholder"] = field.help_text

class RecipientForm(StyleFormMixin, forms.ModelForm):
    """Форма для добавления или редактирования клиентов."""

    class Meta:
        model = Recipient
        exclude = ("owner",)

class MessageForm(StyleFormMixin, forms.ModelForm):
    """Форма для добавления или редактирования сообщений."""

    class Meta:
        model = Message
        exclude = ("owner",)
