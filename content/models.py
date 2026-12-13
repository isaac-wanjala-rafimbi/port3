from django.db import models
from django.core.validators import RegexValidator, FileExtensionValidator


def image():
    return models.ImageField(blank=True, upload_to='photos/', validators=[
        FileExtensionValidator(['jpg','jpeg','png','webp'])])


class Profile(models.Model):
    initials = models.CharField(max_length=6)
    name = models.CharField(max_length=80)
    surname = models.CharField(max_length=60)
    role = models.CharField(max_length=100)
    location = models.CharField(max_length=80)
    bio = models.TextField()
    photo = image()
    email = models.EmailField()
    phone = models.CharField(max_length=15, validators=[RegexValidator(r'^[1-9][0-9]{6,14}$')],
                             help_text='International number, digits only. Used for calls and WhatsApp.')
    linkedin = models.URLField()
    github = models.URLField()

    def __str__(self):
        return f'{self.name} {self.surname}'


class Item(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    position = models.PositiveIntegerField(default=10)
    visible = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ('position', 'pk')

    def __str__(self):
        return self.title


class Skill(Item):
    icon = models.CharField(max_length=15, default='workflow', choices=[
        (i, i.title()) for i in ['workflow','chart','tags','support','database','education']])

    class Meta(Item.Meta):
        verbose_name_plural = 'Skills and education'


class Experience(Item):
    organization = models.CharField(max_length=140)
    dates = models.CharField(max_length=80)


class Project(Item):
    stack = models.CharField(max_length=200)
    link = models.URLField(blank=True)
    photo = image()
    screenshot = models.CharField(max_length=40, blank=True, editable=False)
    details = models.TextField(blank=True)
    featured = models.BooleanField(default=False)

class Photo(models.Model):
    name = models.CharField(max_length=100, primary_key=True)
    data = models.BinaryField()
    created = models.DateTimeField(auto_now_add=True)
