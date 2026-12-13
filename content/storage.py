"""Small portfolio photos live in PostgreSQL alongside their owning records."""
from io import BytesIO
from uuid import uuid4

from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from PIL import Image, ImageOps

from .models import Photo


class PhotoStorage(Storage):
    def _save(self, name, content):
        content.seek(0)
        with Image.open(content) as image:
            image.thumbnail((1600, 1600))
            clean = ImageOps.exif_transpose(image).convert("RGB")
            output = BytesIO()
            clean.save(output, "WEBP", quality=85)
        key = f"photos/{uuid4().hex}.webp"
        Photo.objects.create(name=key, data=output.getvalue())
        return key

    def _open(self, name, mode="rb"):
        return ContentFile(bytes(Photo.objects.get(pk=name).data), name=name)

    def exists(self, name):
        return Photo.objects.filter(pk=name).exists()

    def size(self, name):
        return self._open(name).size

    def url(self, name):
        return "/uploads/" + name
