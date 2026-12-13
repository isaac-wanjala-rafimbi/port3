from django.contrib import admin
from .models import Profile, Skill, Experience, Project

admin.site.site_header = 'IRW Portfolio'
admin.site.index_title = 'Edit your portfolio'


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Profile.objects.exists() and super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Skill, Experience, Project)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'position', 'visible')
    list_editable = ('position', 'visible')
    search_fields = ('title', 'description')

from django import forms


class PhotoForm(forms.ModelForm):
    def clean_photo(self):
        photo = self.cleaned_data.get("photo")
        if photo and not getattr(photo, "_committed", False):
            if photo.size > 3 * 1024 * 1024:
                raise forms.ValidationError("Choose a photo smaller than 3 MB.")
            if photo.image.width * photo.image.height > 20000000:
                raise forms.ValidationError("Choose a photo under 20 megapixels.")
        return photo


ProfileAdmin.form = PhotoForm
ItemAdmin.form = PhotoForm
