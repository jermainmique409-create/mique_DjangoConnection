from django.core.management.base import BaseCommand, CommandError
from django.db import connection
from django.db.utils import OperationalError
from school.models import Student


class Command(BaseCommand):
    help = "Test the database connection."

    def handle(self, *args, **options):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT VERSION();")
                version = cursor.fetchone()[0]
        except OperationalError as error:
            raise CommandError(f"Connection failed: {error}")

        self.stdout.write(f"Engine: {connection.vendor}")
        self.stdout.write(f"Database: {connection.settings_dict['NAME']}")
        self.stdout.write(f"Version: {version}")
        self.stdout.write(f"Students: {Student.objects.count()}")