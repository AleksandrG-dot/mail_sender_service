from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from .forms import RecipientForm, MessageForm
from .models import Recipient, Message


class MainView(TemplateView):
    """Класс для отображения главной страницы."""

    template_name = "mailings/main.html"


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
