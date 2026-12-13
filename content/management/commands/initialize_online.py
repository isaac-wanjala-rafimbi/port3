from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from content.models import Profile


class Command(BaseCommand):
    help = "Seed an empty production DB and issue an initial private setup file."

    def handle(self, **options):
        if not settings.ONLINE:
            raise CommandError("Online settings required.")
        User = get_user_model()
        with transaction.atomic():
            if not Profile.objects.exists():
                call_command("loaddata", "portfolio")
            if not User.objects.exists():
                User.objects.create_superuser("isaac", Profile.objects.get().email, None)
        owner = User.objects.get(username="isaac", is_superuser=True)
        if owner.has_usable_password():
            self.stdout.write("Administrator already active.")
            return
        uid = urlsafe_base64_encode(force_bytes(owner.pk))
        token = default_token_generator.make_token(owner)
        path = reverse("activate", args=(uid, token))
        dest = settings.BASE_DIR / "private-setup.html"
        dest.write_text(
            '<!doctype html><meta charset="utf-8"><meta name="referrer" content="no-referrer">'
            '<title>IRW portfolio setup</title><style>body{font:18px/1.6 system-ui;margin:10%;'
            'color:white;background:#192f50}a{color:#80d6ff}</style>'
            '<h1>IRW portfolio</h1><p>Your username is <b>isaac</b>. Keep this file private. '
            'The link expires after 24 hours or once you set your password.</p>'
            f'<a href="https://isaac-rafimbi.vercel.app{path}">Set my administrator password</a>',
            encoding="utf-8",
        )
        self.stdout.write("Created local private-setup.html.")
