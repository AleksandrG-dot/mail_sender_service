import secrets

from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from config.settings import EMAIL_HOST_USER
from users.forms import UserRegistrationForm
from users.models import User


class UserRegisterView(CreateView):
    """Контроллер для регистрации пользователя."""

    model = User
    form_class = UserRegistrationForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("mailings:main")

    def form_valid(self, form):
        """Метод для кастомизации логики обработки формы. Отправка ссылки на подтверждение почты."""
        user = form.save()
        user.is_active = False
        user.token = secrets.token_hex(16)  # Генерируем токен
        user.save()

        host = self.request.get_host()
        url = f"http://{host}/users/email-confirm/{user.token}"

        send_mail(
            subject="Добро пожаловать в Mail Sender Service!",
            message=f"Для подтверждения почты перейдите по ссылке: {url}",
            from_email=EMAIL_HOST_USER,
            recipient_list=[user.email],
        )
        return super().form_valid(form)


def email_verification(request, token):
    user = get_object_or_404(User, token=token)
    user.is_active = True
    user.save()
    return redirect(reverse("users:login"))
