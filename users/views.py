import secrets

from django.contrib.auth.decorators import login_required, permission_required, user_passes_test
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from config.settings import EMAIL_HOST_USER
from users.forms import UserFormList, UserRegistrationForm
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
    """Контроллер подтверждения почты."""
    user = get_object_or_404(User, token=token)
    user.is_active = True
    user.groups.add(Group.objects.get(name="Users"))
    user.save()
    return redirect(reverse("users:login"))


class UsersListView(PermissionRequiredMixin, ListView):
    """Класс для отображения списка сообщений для массовой рассылки."""

    model = User
    template_name = "users/user_list.html"
    context_object_name = "users"
    form_class = UserFormList
    permission_required = "users.view_user"

    def get_queryset(self):
        """Переопределение метода. Формирования списка пользователей в зависимости статуса пользователя (is_superuser)
        и права на блокировку пользователей (users.can_block_user)."""
        user = self.request.user

        # Если суперпользователь, то выводить всех пользователей: Users и Manager
        if user.is_superuser:
            return super().get_queryset()

        # Если пользователь имеет право на блокировку пользователя (обычно, это менеджер), то выводить только Users
        if user.has_perm("users.can_block_user"):
            return User.objects.filter(groups__name="Users")

        # Если нет вышеперечисленных условий, то выводить ошибку доступа
        return PermissionDenied


@login_required
@permission_required("users.can_block_user", raise_exception=True)
def toggle_user_active(request, user_id):
    """FBV, меняющее is_active пользователя: активен/неактивен"""
    if request.method == "POST":
        user = get_object_or_404(User, id=user_id)

        # Получаем значение из checkbox
        is_active = request.POST.get("is_active") == "on"

        # Обновляем статус пользователя
        user.is_active = is_active
        user.save()

        return redirect("users:users_list")

    return PermissionDenied
