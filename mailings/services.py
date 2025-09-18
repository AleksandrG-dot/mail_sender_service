import smtplib

from django.core.mail import send_mail
from django.shortcuts import redirect
from django.urls import reverse
from django.utils import timezone
from config.settings import EMAIL_HOST_USER

from mailings.models import MailingAttempt, Mailing


class MailingService:
    """Класс для работы с рассылками."""

    @staticmethod
    def send_mailing(request, pk):
        """Функция для отправки рассылки через сайт."""
        # Функцию можно сразу прописывать в urls.py.
        # Но для того, чтобы выдавалось подтверждение отправки, пришлось делать так, как получилось.
        mailing = Mailing.objects.get(pk=pk)
        subject = mailing.message.subject
        message = mailing.message.body
        recipients = [recipient.email for recipient in mailing.recipients.all()]
        from_email = EMAIL_HOST_USER

        try:
            response = send_mail(subject, message, from_email, recipients, fail_silently=False)
        except smtplib.SMTPException as e:
            MailingService.save_attempt(status="not_success", mailing=mailing, response=e)
        else:
            MailingService.save_attempt(status="success", mailing=mailing, response=response)
        finally:
            return redirect(reverse("mailings:mailing_list"))

    @staticmethod
    def save_attempt(status, mailing, response = None):
        """Функция для создания записи о попытке рассылки."""
        attempt = MailingAttempt.objects.create(status=status, server_response=response, mailing=mailing)
        attempt.save()
