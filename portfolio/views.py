from django.shortcuts import render, get_object_or_404
from .models import Project

def index_view(request):
    return render(request, 'portfolio/index.html', {
        'show_splash': True
    })

def projetos_view(request):
    return render(request, 'portfolio/projects.html', {
        'projects': Project.objects.all()
    })

def projeto_detail_view(request, code):
    return render(request, 'portfolio/project_detail.html', {
        'project': get_object_or_404(Project, code=code)
    })

def socials_view(request):
    return render(request, 'portfolio/socials.html')

def external_api_view(request):
    return render(request, 'portfolio/external_api.html')
