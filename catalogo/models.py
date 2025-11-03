from __future__ import annotations
from django.db import models
from django.core.validators import MinValueValidator, RegexValidator
from django.utils.text import slugify

sku_validator = RegexValidator(
    regex=r'^[A-Z0-9\-]+$',
    message='Use apenas letras maiúsculas, números e hífens. Ex.: TSHIRT-PRETO-P-001'
)

class Categoria(models.Model):
    """Categoria mercadológica para agrupar produtos."""
    nome: str = models.CharField(
        'Nome da categoria',
        max_length=100,
        unique=True,
        help_text='Nome exibido publicamente. Ex.: Camisetas',
    )
    slug: str = models.SlugField(
        'Slug',
        max_length=120,
        unique=True,
        help_text='Usado em URLs. Gerado a partir do nome.',
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)

    class Meta:
        ordering = ['nome']
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self) -> str:
        return self.nome

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)


class Produto(models.Model):
    """Produto comercializável."""
    nome: str = models.CharField(
        'Nome do produto',
        max_length=150,
        help_text='Ex.: Camiseta Básica Preta',
    )
    codigo_sku: str = models.CharField(
        'Código SKU',
        max_length=50,
        unique=True,
        db_index=True,
        validators=[sku_validator],
        help_text='Identificador interno único. Ex.: TSHIRT-PRETO-P-001',
    )
    preco_venda = models.DecimalField(
        'Preço de venda',
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text='Preço final em reais. Ex.: 79.90',
    )
    quantidade_estoque = models.PositiveIntegerField(
        'Quantidade em estoque',
        default=0,
        help_text='Unidades disponíveis para venda.',
    )
    esta_ativo = models.BooleanField(
        'Publicado',
        default=True,
        help_text='Se desmarcado, o produto não aparece no site.',
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name='produtos',
        verbose_name='Categoria',
        help_text='Categoria mercadológica do produto.',
    )
    descricao = models.TextField(
        'Descrição detalhada',
        blank=True,
        help_text='Detalhes técnicos e comerciais.',
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        ordering = ['nome']
        indexes = [
            models.Index(fields=['codigo_sku']),
            models.Index(fields=['esta_ativo', 'categoria']),
        ]
        constraints = [
            models.CheckConstraint(
                check=models.Q(preco_venda__gte=0), name='produto_preco_nao_negativo'
            ),
            models.CheckConstraint(
                check=models.Q(quantidade_estoque__gte=0), name='produto_estoque_nao_negativo'
            ),
        ]
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'

    def __str__(self) -> str:
        return f"{self.nome} [{self.codigo_sku}]"

    def clean(self) -> None:
        self.codigo_sku = self.codigo_sku.strip().upper().replace(' ', '-')

    @property
    def preco_formatado(self) -> str:
        return f"R$ {self.preco_venda:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')

class ImagemProduto(models.Model):
    produto = models.ForeignKey(
        Produto, on_delete=models.CASCADE, related_name='imagens', verbose_name='Produto'
    )
    url = models.URLField('URL da imagem')
    ordem = models.PositiveSmallIntegerField('Ordem', default=0)

    class Meta:
        ordering = ['ordem']
        verbose_name = 'Imagem do produto'
        verbose_name_plural = 'Imagens do produto'

    def __str__(self) -> str:
        return f"Imagem de {self.produto.nome} (ordem {self.ordem})"