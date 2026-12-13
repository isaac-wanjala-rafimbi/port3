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
