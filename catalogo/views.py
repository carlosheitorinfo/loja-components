from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Produto, Categoria

def produto_lista_view(request: HttpRequest) -> HttpResponse:
    """Lista pública de produtos com filtro e paginação."""
    queryset = Produto.objects.select_related('categoria').filter(esta_ativo=True)

    termo_busca = request.GET.get('q', '').strip()
    if termo_busca:
        queryset = queryset.filter(nome__icontains=termo_busca)

    slug_categoria = request.GET.get('categoria')
    if slug_categoria:
        queryset = queryset.filter(categoria__slug=slug_categoria)

    paginator = Paginator(queryset, 12)
    page_obj = paginator.get_page(request.GET.get('page'))

    contexto = {
        'produtos': page_obj,
        'termo_busca': termo_busca,
        'categoria_ativa': slug_categoria,
        'categorias': Categoria.objects.all(),
    }
    return render(request, 'catalogo/produtos.html', contexto)

def produto_detalhe_view(request: HttpRequest, pk: int) -> HttpResponse:
    produto = get_object_or_404(
        Produto.objects.select_related('categoria').prefetch_related('imagens'),
        pk=pk,
        esta_ativo=True,
    )
    return render(request, 'catalogo/produto_detalhe.html', {'produto': produto})