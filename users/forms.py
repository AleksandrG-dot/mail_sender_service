from django import forms
from django.contrib.auth.forms import AuthenticationForm, SetPasswordForm, UserCreationForm
from django.forms import BooleanField

from users.models import User


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"


class UserRegistrationForm(UserCreationForm):
    """Форма для регистрации новых пользователей."""

    # Переопределяем поле username
    username = forms.CharField(
        required=False,  # Делаем поле необязательным
        max_length=50,  # Максимальная длина по умолчанию для username
        validators=[],  # Убираем валидатор уникальности
        label="Имя пользователя",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Введите Ваше имя",
            }
        ),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "phone", "country", "password1", "password2")
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "example@skystore.ru"}),
            "phone": forms.TelInput(attrs={"class": "form-control"}),
            "country": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].widget = forms.PasswordInput(
            attrs={"class": "form-control", "placeholder": "Введите пароль", "autocomplete": "new-password"}
        )
        self.fields["password2"].widget = forms.PasswordInput(
            attrs={"class": "form-control", "placeholder": "Повторите пароль", "autocomplete": "new-password"}
        )


class UserAuthenticationForm(StyleFormMixin, AuthenticationForm):
    """Форма для авторизации пользователей."""

    class Meta:
        model = User
        fields = ("email", "password")


class UserSetPasswordForm(StyleFormMixin, SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super(UserSetPasswordForm, self).__init__(*args, **kwargs)
