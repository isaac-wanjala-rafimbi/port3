from pathlib import Path
from shutil import copy2
from tempfile import mkdtemp

from django.conf import settings
from django.core.management.base import BaseCommand
from content.models import Profile, Project
from content.views import home


class Command(BaseCommand):
    help = 'Create a fresh public-only build and print its directory.'

    def handle(self, **options):
        base = settings.BASE_DIR
        root = base / 'public'
        root.mkdir(exist_ok=True)
        build = Path(mkdtemp(dir=root))
        assets = ['portfolio.css', 'manrope.woff2', 'manrope-license.txt', 'lucide-license.txt']
        profile = Profile.objects.get()
        if not profile.photo:
            assets.append('images/isaac.jpeg')
        projects = Project.objects.filter(visible=True)
        assets.extend(p.screenshot for p in projects if p.screenshot)
        for name in assets:
            dest = build / name
            dest.parent.mkdir(exist_ok=True)
            copy2(base / name, dest)
        for obj in [profile, *projects]:
            if obj.photo:
                dest = build / 'uploads' / obj.photo.name
                dest.parent.mkdir(parents=True, exist_ok=True)
                copy2(obj.photo.path, dest)
        (build / '.vercelignore').write_text('.env*\n.gitignore\n')
        (build / 'index.html').write_bytes(home(None).content)
        self.stdout.write(str(build))
