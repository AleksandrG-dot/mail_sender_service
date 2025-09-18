from django.contrib.auth.models import Permission, Group
from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Загрузка данных о правах и группах."

    def handle(self, *args, **kwargs):
        # Удаляем существующие записи
        Permission.objects.all().delete()
        Group.objects.all().delete()

        # Загружаем данные из фикстуры users_fixture_old.json
        call_command("loaddata", "perms_group_fixture.json")
        self.stdout.write(self.style.SUCCESS("Successfully loaded users_group fixture"))
