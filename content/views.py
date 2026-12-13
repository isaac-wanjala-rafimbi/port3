from django.shortcuts import render
from .models import Profile, Skill, Experience, Project


def home(request):
    projects = Project.objects.filter(visible=True)
    return render(request, 'home.html', {
        'profile': Profile.objects.get(),
        'skills': Skill.objects.filter(visible=True),
        'jobs': Experience.objects.filter(visible=True),
        'featured': projects.filter(featured=True),
        'projects': projects.filter(featured=False),
    })


def first_login(request):
    """Offer initial setup only on this computer and only for an empty user table."""
    from django.contrib import admin
    from django.contrib.auth import get_user_model, login
    from django.contrib.auth.forms import UserCreationForm
    from django.db import transaction
    from django.http import Http404
    from django.shortcuts import redirect

    if request.META.get('REMOTE_ADDR') not in ('127.0.0.1', '::1'):
        raise Http404
    users = get_user_model().objects
    if users.exists():
        return admin.site.login(request)
    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        with transaction.atomic():
            if users.exists():
                return redirect('admin:login')
            user = form.save(commit=False)
            user.is_superuser = user.is_staff = True
            user.save()
        login(request, user)
        return redirect('admin:index')
    return render(request, 'setup.html', {'form': form})

def photo(request, name):
    from django.http import Http404, HttpResponse
    from django.shortcuts import get_object_or_404
    from .models import Photo

    if not (Profile.objects.filter(photo=name).exists() or
            Project.objects.filter(photo=name, visible=True).exists() or
            request.user.is_staff):
        raise Http404
    return HttpResponse(bytes(get_object_or_404(Photo, pk=name).data), content_type="image/webp")
