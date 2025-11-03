# UC1 — Django Starter com Clean Code

Projeto didático para aulas 11–13: Admin, ORM, Models, Partials, Integração e Publicação.

## Requisitos
- Python 3.11+
- venv
- pip

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
# acesse http://127.0.0.1:8000/admin/
```

## Conteúdo do projeto
- `catalogo/models.py` com nomes descritivos: `codigo_sku`, `preco_venda`, `quantidade_estoque`, `esta_ativo`.
- Validações: `RegexValidator` para `codigo_sku`, `CheckConstraint` para preço e estoque não negativos.
- Admin otimizado: filtros, busca, edição em lista, ações de publicar/despublicar.
- Templates com **partials**: `_navbar`, `_footer`, `_alert`, `_produto_card`, `_paginacao`.
- View de lista com filtro por termo e categoria e paginação.
- Tag de template `brl` para moeda.
- Configuração de `TIME_ZONE='America/Sao_Paulo'` e `LANGUAGE_CODE='pt-br'`.

## Fluxo recomendado
1. Crie categorias no admin.
2. Cadastre produtos com `esta_ativo=False` para revisão.
3. Publique via ação do admin.
4. Verifique listagem pública em `/produtos/` e detalhe em `/produtos/<id>/`.

## Convenções aplicadas
- Nomes que explicam a regra de negócio.
- `help_text` e `verbose_name` para UX do admin.
- Lógica de apresentação em templates e filtros.
- Regras invariantes no model (`clean`, `validators`, `constraints`).
- Performance com `select_related` e `prefetch_related`.

## Próximos passos sugeridos
- Permissões por grupos: “conteudistas” e “operadores”.
- Campo `published_at` com workflow de publicação.
- Upload de imagem com `ImageField` e `Pillow`.