from django.contrib.auth import get_user_model
from django.test import TestCase
from django.core.management import call_command
from django.core.files.uploadedfile import SimpleUploadedFile
from django.conf import settings
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from .models import Skill, Project, Profile


class EditorTests(TestCase):
    fixtures = ['portfolio']

    def test_admin(self):
        url = '/admin/content/skill/1/change/'
        self.assertEqual(self.client.get(url).status_code, 302)
        self.client.force_login(get_user_model().objects.create_superuser('tester'))
        response = self.client.post(url, dict(title='New skill', description='<script>', position=1,
                                              visible='on', icon='chart', _save='Save'))
        self.assertEqual(response.status_code, 302)
        self.assertContains(self.client.get('/'), 'New skill')
        self.assertContains(self.client.get('/'), '&lt;script&gt;')

    def test_export(self):
        image = (settings.BASE_DIR / 'images/isaac.jpeg').read_bytes()
        with TemporaryDirectory() as tmp, self.settings(MEDIA_ROOT=Path(tmp)/'uploads'):
            profile = Profile.objects.get()
            profile.photo = SimpleUploadedFile('new.jpg', image, content_type='image/jpeg')
            profile.full_clean()
            profile.save()
            Skill.objects.update(visible=False)
            Project.objects.filter(featured=True).update(visible=False)
            output = StringIO()
            with self.settings(BASE_DIR=Path(tmp)):
                from shutil import copy2
                for file in ('portfolio.css','manrope.woff2','manrope-license.txt','lucide-license.txt'):
                    copy2(Path(__file__).resolve().parents[1]/file, Path(tmp)/file)
                Project.objects.update(screenshot='')
                call_command('export_site', stdout=output)
            build = Path(output.getvalue().strip())
            html = (build/'index.html').read_text(encoding='utf8')
            self.assertNotIn('Workflow automation', html)
            self.assertNotIn('Global Job Intelligence Agent', html)
            self.assertIn('uploads/photos/new.jpg', html)
            self.assertTrue((build/'uploads/photos/new.jpg').exists())
            self.assertFalse((build/'db.sqlite3').exists())

from django.test import LiveServerTestCase
from urllib.request import urlopen


class LauncherTests(LiveServerTestCase):
    port = 8127
    host = '127.0.0.1'

    def test_portfolio_login(self):
        with urlopen(self.live_server_url + '/admin/', timeout=5) as response:
            self.assertIn(b'IRW Portfolio', response.read())


class FirstLoginTests(TestCase):
    def test_setup_once(self):
        url = '/admin/login/'
        self.assertContains(self.client.get('/admin/', follow=True), 'Create your admin account')
        self.assertEqual(self.client.get(url, REMOTE_ADDR='192.0.2.1').status_code, 404)
        import secrets
        password = secrets.token_urlsafe(20)
        response = self.client.post(url, {'username': 'owner', 'password1': password,
                                         'password2': password}, follow=True)
        self.assertContains(response, 'Edit your portfolio')
        self.client.logout()
        self.assertNotContains(self.client.get(url), 'Create your admin account')
        self.assertEqual(get_user_model().objects.filter(is_superuser=True).count(), 1)
