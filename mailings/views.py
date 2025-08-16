from django.shortcuts import redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from .forms import RecipientForm, MessageForm, MailingFormCreate, MailingFormUpdate
from .models import Recipient, Message, Mailing
from .services import MailingService


class MainView(TemplateView):
    """Класс для отображения главной страницы."""

    template_name = "mailings/main.html"

    def get_context_data(self, **kwargs):
        """Метод добавления дополнительных параметров в контекст."""
        context = super().get_context_data(**kwargs)
        context["mailings"] = Mailing.objects.filter().distinct().count()  #filter(is_disabled=False).
        context["active_mailings"] = Mailing.objects.filter(status="started").distinct().count()
        context["recipients"] = Recipient.objects.filter().distinct().count()
        return context

class RecipientListView(ListView):
    """Класс для отображения списка клиентов."""

    model = Recipient
    context_object_name = "recipients"


class RecipientDetailView(DetailView): #(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    """Класс для отображения подробной информации о клиенте."""

    model = Recipient
    context_object_name = "recipient"


class RecipientCreateView(CreateView): #(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Класс для добавления нового клиента."""

    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy("mailings:recipient_list")


class RecipientUpdateView(UpdateView): #(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    """Класс для редактирования информации о клиенте."""

    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy("mailings:recipient_list")


class RecipientDeleteView(DeleteView): #(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Класс для удаления клиента."""

    model = Recipient
    template_name = "mailings/confirm_delete.html"
    success_url = reverse_lazy("mailings:recipient_list")


class MessageListView(ListView):  #(LoginRequiredMixin, ListView):
    """Класс для отображения списка сообщений для массовой рассылки."""

    model = Message
    context_object_name = "messages"


class MessageDetailView(DetailView):  #(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    """Класс для отображения полного текста рассылки."""

    model = Message
    context_object_name = "message"


class MessageCreateView(CreateView):  #(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Класс для добавления нового сообщения."""

    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("mailings:message_list")


class MessageUpdateView(UpdateView):  #(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    """Класс для редактирования сообщения."""

    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("mailings:message_list")


class MessageDeleteView(DeleteView):  #(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Класс для удаления сообщения."""

    model = Message
    template_name = "mailings/confirm_delete.html"
    success_url = reverse_lazy("mailings:message_list")


class MailingListView(ListView):  #(LoginRequiredMixin, ListView):
    """Класс для отображения списка рассылок."""

    model = Mailing
    context_object_name = "mailings"


class MailingDetailView(DetailView):  #(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    """Класс для отображения полной информации о рассылке."""

    model = Mailing
    context_object_name = "mailing"


class MailingCreateView(CreateView):  #(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    """Класс для добавления новой рассылки."""

    model = Mailing
    form_class = MailingFormCreate
    success_url = reverse_lazy("mailings:mailing_list")


class MailingUpdateView(UpdateView):  #(LoginRequiredMixin, UpdateView):
    """Класс для редактирования рассылки."""

    model = Mailing
    form_class = MailingFormUpdate
    success_url = reverse_lazy("mailings:mailing_list")


class MailingDeleteView(DeleteView):  #(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    """Класс для удаления рассылки."""

    model = Mailing
    success_url = reverse_lazy("mailings:mailing_list")
    template_name = "mailings/confirm_delete.html"

class MailingSendMailing(DeleteView):
    """Представление для подтверждения отправки рассылки"""

    model = Mailing
    success_url = reverse_lazy("mailings:mailing_list")
    template_name = "mailings/confirm_send_mailing.html"

    def form_valid(self, form):
        MailingService.send_mailing(None,self.kwargs['pk'])
        return redirect(reverse("mailings:mailing_list"))
