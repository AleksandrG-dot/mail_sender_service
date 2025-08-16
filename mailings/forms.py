from django import forms
from django.forms import ValidationError, BooleanField, DateTimeField

from .models import Recipient, Message, Mailing

class StyleFormMixin:
    """Миксин для стилизации формы."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs['class']="form-check-input"
            # elif isinstance(field, DateTimeField):
            #     field.widget = forms.DateTimeInput(attrs={"class": "form-control", "type": "datetime-local", "style": "width: 10em;"})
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


class MailingFormUpdate(StyleFormMixin, forms.ModelForm):
    """Форма для добавления или редактирования рассылок."""

    class Meta:
        model = Mailing
        exclude = ("owner", "is_disabled")


class MailingFormCreate(StyleFormMixin, forms.ModelForm):
    """Форма для добавления или редактирования рассылок."""

    class Meta:
        model = Mailing
        exclude = ("owner", "is_disabled")

    def __init__(self, *args, **kwargs):
        """Метод для стилизации формы."""
        super().__init__(*args, **kwargs)

        self.fields["start_at"].widget = forms.DateTimeInput(
            attrs={"class": "form-control", "type": "datetime-local", "style": "width: 10em;"}
        )
        self.fields["end_at"].widget = forms.DateTimeInput(
            attrs={"class": "form-control", "type": "datetime-local", "style": "width: 11em;"}
        )
