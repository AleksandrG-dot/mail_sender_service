from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from .forms import RecipientForm
from .models import Recipient


class MainView(TemplateView):
    """Класс для отображения главной страницы."""

    template_name = "mailings/main.html"


class RecipientListView(ListView):
    """Класс для отображения списка клиентов."""

    model = Recipient
    context_object_name = "recipients"




class RecipientDetailView(DetailView):
    """Класс для отображения подробной информации о клиенте."""

    model = Recipient
    # permission_required = "mailings.view_recipient"
    context_object_name = "recipient"


class RecipientCreateView(CreateView):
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


