from django.contrib import admin
from .models import Categoria, Produto, ImagemProduto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'slug', 'criado_em')
    search_fields = ('nome',)
    prepopulated_fields = {'slug': ('nome',)}

@admin.action(description='Publicar produtos selecionados')
def acao_publicar(modeladmin, request, queryset):
    queryset.update(esta_ativo=True)

@admin.action(description='Despublicar produtos selecionados')
def acao_despublicar(modeladmin, request, queryset):
    queryset.update(esta_ativo=False)

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'codigo_sku', 'preco_venda', 'quantidade_estoque',
                    'esta_ativo', 'categoria', 'atualizado_em')
    list_filter = ('esta_ativo', 'categoria')
    search_fields = ('nome', 'codigo_sku', 'descricao')
    list_editable = ('preco_venda', 'quantidade_estoque', 'esta_ativo')
    autocomplete_fields = ('categoria',)
    readonly_fields = ('criado_em', 'atualizado_em')
    fieldsets = (
        ('Identificação', {'fields': ('nome', 'codigo_sku', 'categoria')}),
        ('Comercial', {'fields': ('preco_venda', 'quantidade_estoque', 'esta_ativo')}),
        ('Conteúdo', {'fields': ('descricao',)}),
        ('Auditoria', {'fields': ('criado_em', 'atualizado_em'), 'classes': ('collapse',)}),
    )
    actions = [acao_publicar, acao_despublicar]

@admin.register(ImagemProduto)
class ImagemProdutoAdmin(admin.ModelAdmin):
    list_display = ('produto', 'ordem', 'url')
    list_editable = ('ordem',)
    search_fields = ('produto__nome', 'produto__codigo_sku')