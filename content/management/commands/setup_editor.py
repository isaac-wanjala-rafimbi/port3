from django.core.management import call_command
from django.core.management.base import BaseCommand
from content.models import Profile


class Command(BaseCommand):
    def handle(self, **options):
        call_command('migrate', verbosity=0)
        if not Profile.objects.exists():
            call_command('loaddata', 'portfolio')
