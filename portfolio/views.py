import requests
from django.shortcuts import render, get_object_or_404, redirect
from .models import Project, Technology, Skill, Degree, CurriculumUnit
from django.contrib import messages

API_BASE_URL = "https://maximonunes-a22408741.pw.deisi.ulusofona.pt/tascas/api"  
API_KEY  = "bXL5jntdAu2QH8p4ComN_AlgLiFtHEg6wFMGBu9WKr8"                                  #  change this

HEADERS = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json",
}

requests.packages.urllib3.disable_warnings()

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

def about_view(request):
    return render(request, 'portfolio/about.html')

def making_of_view(request):
    return render(request, 'portfolio/making-of.html')

def techs_view(request):
    return render(request, 'portfolio/techs.html', {
        'techs': Technology.objects.all()
    })

def skills_view(request):
    return render(request, 'portfolio/skills.html', {
        'skills': Skill.objects.all()
    })

def courses_view(request):
    return render(request, 'portfolio/courses.html', {
        'courses': Degree.objects.all()
    })

def ucs_view(request):
    return render(request, 'portfolio/ucs.html', {
        'ucs': CurriculumUnit.objects.all()
    })

# --- external api
def tasca_list(request):
    """Lista de Tascas + Filtro + Criação"""
    url = f"{API_BASE_URL}/tascas/"   # <-- URL corrigida (sem duplicação)

    params = {
        'page': request.GET.get('page', 1),
        'page_size': request.GET.get('page_size', 10),
        'nome': request.GET.get('nome', ''),
    }

    try:
        resp = requests.get(url, headers=HEADERS, params=params, timeout=15, verify=False)
        resp.raise_for_status()
        data = resp.json()
        tascas = data.get('items', [])
        count = data.get('count', 0)
        error = None
    except Exception as e:
        tascas = []
        count = 0
        error = f"Erro ao carregar lista: {str(e)}"
        print(error)

    # Criação (POST)
    if request.method == 'POST':
        payload = {
            "nome": request.POST.get('nome'),
            "morada": request.POST.get('morada'),
            "cidade": request.POST.get('cidade'),
            "telefone": request.POST.get('telefone') or None,
        }
        try:
            post_resp = requests.post(url, headers=HEADERS, json=payload, verify=False)
            post_resp.raise_for_status()
            messages.success(request, "Tasca criada com sucesso!")
            return redirect('tasca_list')
        except Exception as e:
            messages.error(request, f"Erro ao criar: {str(e)}")

    context = {
        'tascas': tascas,
        'count': count,
        'error': error,
        'nome_filter': params['nome'],
    }
    return render(request, 'portfolio/tasca_list.html', context)


def tasca_detail(request, tasca_id):
    """Detalhe + Editar + Apagar"""
    detail_url = f"{API_BASE_URL}/tascas/{tasca_id}/"

    # GET detail
    try:
        resp = requests.get(detail_url, headers=HEADERS, timeout=10, verify=False)
        resp.raise_for_status()
        tasca = resp.json()
    except Exception as e:
        messages.error(request, f"Erro ao carregar tasca: {str(e)}")
        return redirect('tasca_list')

    # UPDATE (PUT)
    if request.method == 'POST' and request.POST.get('_method') == 'PUT':
        payload = {
            "nome": request.POST.get('nome'),
            "morada": request.POST.get('morada'),
            "cidade": request.POST.get('cidade'),
            "telefone": request.POST.get('telefone') or None,
        }
        try:
            put_resp = requests.put(detail_url, headers=HEADERS, json=payload, verify=False)
            put_resp.raise_for_status()
            messages.success(request, "Tasca atualizada com sucesso!")
            return redirect('tasca_detail', tasca_id=tasca_id)
        except Exception as e:
            messages.error(request, f"Erro ao atualizar: {str(e)}")

    # DELETE
    if request.method == 'POST' and request.POST.get('_method') == 'DELETE':
        try:
            del_resp = requests.delete(detail_url, headers=HEADERS, verify=False)
            del_resp.raise_for_status()
            messages.success(request, "Tasca apagada com sucesso!")
            return redirect('tasca_list')
        except Exception as e:
            messages.error(request, f"Erro ao apagar: {str(e)}")

    context = {'tasca': tasca}
    return render(request, 'portfolio/tasca_detail.html', context)
