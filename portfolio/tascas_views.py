import requests
from django.shortcuts import render, redirect
from django.contrib import messages

API_BASE = "https://maximonunes-a22408741.pw.deisi.ulusofona.pt/tascas/api/"  
API_KEY  = "bXL5jntdAu2QH8p4ComN_AlgLiFtHEg6wFMGBu9WKr8"                                  #  change this

HEADERS = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json",
}


def _get(path, params=None):
    return requests.get(f"{API_BASE}{path}", headers=HEADERS, params=params, timeout=10)


def _post(path, data):
    return requests.post(f"{API_BASE}{path}", headers=HEADERS, json=data, timeout=10)


def _put(path, data):
    return requests.put(f"{API_BASE}{path}", headers=HEADERS, json=data, timeout=10)


def _delete(path):
    return requests.delete(f"{API_BASE}{path}", headers=HEADERS, timeout=10)


def tascas_list(request):
    """GET /tascas/  - list with optional name filter.
       POST form  creates a new tasca."""

    if request.method == "POST":
        payload = {
            "nome":     request.POST.get("nome", "").strip(),
            "morada":   request.POST.get("morada", "").strip(),
            "cidade":   request.POST.get("cidade", "").strip(),
            "telefone": request.POST.get("telefone", "").strip() or None,
        }
        resp = _post("/tascas/", payload)
        if resp.ok:
            messages.success(request, f"Tasca \"{payload['nome']}\" criada com sucesso.")
        else:
            messages.error(request, f"Erro ao criar tasca: {resp.text}")
        return redirect("tascas_list")

    PAGE_SIZE_OPTIONS = [10, 25, 50]

    nome_filter = request.GET.get("nome", "").strip()
    page        = int(request.GET.get("page", 1))
    page_size   = int(request.GET.get("page_size", 10))
    if page_size not in PAGE_SIZE_OPTIONS:
        page_size = 10

    params = {"page": page, "page_size": page_size}
    if nome_filter:
        params["nome"] = nome_filter

    try:
        resp  = _get("/tascas/", params=params)
        data  = resp.json() if resp.ok else {}
        tascas = data.get("items", [])
        count  = data.get("count", 0)
        error  = None if resp.ok else f"API error {resp.status_code}"
    except Exception as e:
        tascas, count, error = [], 0, str(e)

    return render(request, "portfolio/tasca_list.html", {
        "tascas":           tascas,
        "count":            count,
        "page_size_options": PAGE_SIZE_OPTIONS,
        "nome_filter": nome_filter,
        "page":        int(page),
        "page_size":   int(page_size),
        "error":       error,
        "api_docs":    f"{API_BASE.rstrip('/tascas/api')}/tascas/api/docs",
    })


def tasca_detail(request, tasca_id):
    """GET /tascas/{id}/"""
    try:
        resp = _get(f"/tascas/{tasca_id}/")
        if resp.ok:
            tasca = resp.json()
            error = None
        else:
            tasca = None
            error = f"API error {resp.status_code}"
    except Exception as e:
        tasca, error = None, str(e)

    return render(request, "portfolio/tasca_detail.html", {
        "tasca": tasca,
        "error": error,
    })


def tasca_edit(request, tasca_id):
    """GET  show pre-filled form.
       POST PUT to API."""
    if request.method == "POST":
        payload = {
            "nome":     request.POST.get("nome", "").strip(),
            "morada":   request.POST.get("morada", "").strip(),
            "cidade":   request.POST.get("cidade", "").strip(),
            "telefone": request.POST.get("telefone", "").strip() or None,
        }
        resp = _put(f"/tascas/{tasca_id}/", payload)
        if resp.ok:
            messages.success(request, "Tasca atualizada com sucesso.")
            return redirect("tasca_detail", tasca_id=tasca_id)
        else:
            messages.error(request, f"Erro ao atualizar: {resp.text}")

    # fetch current data to pre-fill form
    try:
        resp  = _get(f"/tascas/{tasca_id}/")
        tasca = resp.json() if resp.ok else {}
        error = None if resp.ok else f"API error {resp.status_code}"
    except Exception as e:
        tasca, error = {}, str(e)

    return render(request, "portfolio/tasca_edit.html", {
        "tasca": tasca,
        "tasca_id": tasca_id,
        "error": error,
    })


def tasca_delete(request, tasca_id):
    """POST  DELETE from API, then redirect to list."""
    if request.method == "POST":
        try:
            resp = _delete(f"/tascas/{tasca_id}/")
            if resp.ok:
                messages.success(request, f"Tasca #{tasca_id} apagada.")
            else:
                messages.error(request, f"Erro ao apagar: {resp.text}")
        except Exception as e:
            messages.error(request, str(e))
    return redirect("tascas_list")
