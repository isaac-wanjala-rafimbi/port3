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
