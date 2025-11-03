from django.contrib import admin
from django.urls import path
from .views import home_view
from catalogo.views import produto_lista_view, produto_detalhe_view

urlpatterns = [
    path('admin/', admin.site.urls, name='admin'),
    path('', home_view, name='home'),
    path('produtos/', produto_lista_view, name='produto_lista'),
    path('produtos/<int:pk>/', produto_detalhe_view, name='produto_detalhe'),
]