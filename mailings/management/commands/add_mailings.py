from django.core.management import call_command
from django.core.management.base import BaseCommand

from mailings.models import Recipient, Message, Mailing, MailingAttempt


class Command(BaseCommand):
    help = "Загрузка данных о пользователях из фикстур."

    def handle(self, *args, **kwargs):
        # Удаляем существующие записи
        MailingAttempt.objects.all().delete()
        Mailing.objects.all().delete()
        Message.objects.all().delete()
        Recipient.objects.all().delete()

        # Загружаем данные из фикстуры mailings_fixture.json
        call_command("loaddata", "mailings_fixture.json")
        self.stdout.write(self.style.SUCCESS("Successfully loaded mailings all_data from fixture"))
