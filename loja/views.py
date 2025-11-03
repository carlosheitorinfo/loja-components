from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

def home_view(request: HttpRequest) -> HttpResponse:
    """Página inicial pública."""
    return render(request, 'home.html')