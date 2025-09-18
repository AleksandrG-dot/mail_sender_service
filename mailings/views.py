from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import DetailView, ListView, TemplateView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from .forms import MailingFormCreate, MailingFormUpdate, MailingManagerFormUpdate, MessageForm, RecipientForm
from .models import Mailing, Message, Recipient, MailingAttempt
from .services import MailingService


class MainView(TemplateView):
    """Класс для отображения главной страницы."""

    template_name = "mailings/main.html"

    def get_context_data(self, **kwargs):
        """Метод добавления дополнительных параметров в контекст."""
        context = super().get_context_data(**kwargs)
        context["mailings"] = Mailing.objects.filter(is_disabled=False).distinct().count()
        context["active_mailings"] = Mailing.objects.filter(status="started", is_disabled=False).distinct().count()
        context["recipients"] = Recipient.objects.filter().distinct().count()
        return context


class RecipientListView(LoginRequiredMixin, ListView):
    """Класс для отображения списка клиентов."""

    model = Recipient
    context_object_name = "recipients"

    def get_queryset(self):
        """Переопределение метода. Формирования списка клиентов в зависимости от группы пользователя."""
        user = self.request.user

        if user.groups.filter(name="Managers").exists():
            return self.model.objects.all()
        return user.recipients.all()


class RecipientDetailView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, DetailView):
    """Класс для отображения подробной информации о клиенте."""

    model = Recipient
    context_object_name = "recipient"
    permission_required = "mailings.view_recipient"

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность просматривать клиентов только для owner и Managers
        """
        return (
            self.request.user == self.get_object().owner or self.request.user.groups.filter(name="Managers").exists()
        )


class RecipientCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Класс для добавления нового клиента."""

    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy("mailings:recipient_list")
    permission_required = "mailings.add_recipient"

    def form_valid(self, form):
        """Присваивает полю owner текущего авторизованного пользователя"""
        recipient = form.save(commit=False)
        recipient.owner = self.request.user
        recipient.save()
        return super().form_valid(form)


class RecipientUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, UpdateView):
    """Класс для редактирования информации о клиенте."""

    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy("mailings:recipient_list")
    permission_required = "mailings.change_recipient"

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность обновлять клиентов только для owner
        """
        return self.request.user == self.get_object().owner


class RecipientDeleteView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, DeleteView):
    """Класс для удаления клиента."""

    model = Recipient
    template_name = "mailings/confirm_delete.html"
    success_url = reverse_lazy("mailings:recipient_list")
    permission_required = "mailings.delete_recipient"

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность удалять клиентов только для owner
        """
        return self.request.user == self.get_object().owner


class MessageListView(LoginRequiredMixin, ListView):
    """Класс для отображения списка сообщений для массовой рассылки."""

    model = Message
    context_object_name = "messages"


class MessageDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    """Класс для отображения полного текста рассылки."""

    model = Message
    context_object_name = "message"
    permission_required = "mailings.view_message"


class MessageCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Класс для добавления нового сообщения."""

    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("mailings:message_list")
    permission_required = "mailings.add_message"

    def form_valid(self, form):
        """Присваивает полю owner текущего авторизованного пользователя"""
        message = form.save(commit=False)
        message.owner = self.request.user
        message.save()
        return super().form_valid(form)


class MessageUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    """Класс для редактирования сообщения."""

    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("mailings:message_list")
    permission_required = "mailings.change_message"


class MessageDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Класс для удаления сообщения."""

    model = Message
    template_name = "mailings/confirm_delete.html"
    success_url = reverse_lazy("mailings:message_list")
    permission_required = "mailings.delete_message"


class MailingListView(LoginRequiredMixin, ListView):
    """Класс для отображения списка рассылок."""

    model = Mailing
    context_object_name = "mailings"

    def get_queryset(self):
        """Переопределение метода. Формирования списка клиентов в зависимости от группы пользователя."""
        user = self.request.user

        if user.groups.filter(name="Managers").exists():
            return self.model.objects.all()
        return user.mailings.all()


class MailingDetailView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, DetailView):
    """Класс для отображения полной информации о рассылке."""

    model = Mailing
    context_object_name = "mailing"
    permission_required = "mailings.view_mailing"

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность просматривать рассылки только для owner и Managers
        """
        return (
            self.request.user == self.get_object().owner or self.request.user.groups.filter(name="Managers").exists()
        )


class MailingCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Класс для добавления новой рассылки."""

    model = Mailing
    form_class = MailingFormCreate
    success_url = reverse_lazy("mailings:mailing_list")
    permission_required = "mailings.add_mailing"

    def form_valid(self, form):
        """Присваивает полю owner текущего авторизованного пользователя"""
        mailing = form.save(commit=False)
        mailing.owner = self.request.user
        mailing.save()
        return super().form_valid(form)


class MailingUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, UpdateView):
    """Класс для редактирования рассылки."""

    model = Mailing
    success_url = reverse_lazy("mailings:mailing_list")
    permission_required = "mailings.change_mailing"

    def get_form_class(self):
        """
        Если у пользователя есть право отключать рассылки, то выводится форма MailingManagerFormUpdate,
        дающая только права на отключение рассылки (без возможности редактирования)
        """
        user = self.request.user
        if user.has_perm("mailings.can_disable_mailing") and not user == self.object.owner:
            return MailingManagerFormUpdate
        elif user == self.object.owner:
            return MailingFormUpdate
        return PermissionDenied

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность редактировать рассылки только для owner и пользователю
        с правом на отключение рассылки
        """
        return (
            self.request.user == self.get_object().owner or self.request.user.groups.filter(name="Managers").exists()
        )


class MailingDeleteView(LoginRequiredMixin, PermissionRequiredMixin, UserPassesTestMixin, DeleteView):
    """Класс для удаления рассылки."""

    model = Mailing
    success_url = reverse_lazy("mailings:mailing_list")
    template_name = "mailings/confirm_delete.html"
    permission_required = "mailings.delete_mailing"

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность удалять рассылки только для owner
        """
        return self.request.user == self.get_object().owner


class MailingSendMailing(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """Представление для подтверждения отправки рассылки"""

    model = Mailing
    success_url = reverse_lazy("mailings:mailing_list")
    template_name = "mailings/confirm_send_mailing.html"

    def form_valid(self, form):
        MailingService.send_mailing(None, self.kwargs["pk"])
        return redirect(reverse("mailings:mailing_list"))

    def test_func(self):
        """
        UserPassesTestMixin даёт возможность отправлять рассылки если она не отключена (is_disabled=True)
        """
        return not self.get_object().is_disabled


class StatisticsView(LoginRequiredMixin, TemplateView):
    """Класс для отображения страницы со статистикой по рассылкам."""

    template_name = "mailings/statistics.html"

    def get_context_data(self, **kwargs):
        """Метод для добавления дополнительных параметров в контекст."""

        context = super().get_context_data(**kwargs)
        user = self.request.user
        mailings = user.mailings.all()

        successful = 0
        not_successful = 0

        for mailing in mailings:
            if mailing.attempts.filter(status="success"):
                successful += 1
            elif mailing.attempts.filter(status="not_success"):
                not_successful += 1
        context["total"] = successful + not_successful
        context["success"] = successful
        context["not_success"] = not_successful

        return context