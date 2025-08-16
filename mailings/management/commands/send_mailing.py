from django.core.management import BaseCommand
from django.utils import timezone

from mailings.models import Mailing
from mailings.services import MailingService


class Command(BaseCommand):
    help_text = "Команда отправки рассылки через командную строку."

    def handle(self, *args, **options):
        mailings = Mailing.objects.filter(status__in=("started", )) # Только для активных рассылок (статус - запущена)
        current_date = timezone.now()

        for mailing in mailings:
            if mailing.end_at >= current_date:
                MailingService.send_mailing(None, mailing.pk)
