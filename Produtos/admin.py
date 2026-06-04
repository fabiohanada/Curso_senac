from django.contrib import admin
from django.utils.html import mark_safe

from Produtos.models import Produto, Categoria, Pedido, Departamento

# Register your models here.
class ProdutoAdmin(admin.ModelAdmin):
    #colunas exibidas
    list_display = ['id', 'pre_visualizar', 'nome', 'preco', 'estoque', 'lancamento', 'data_criacao', 'codigo_barras', 'cor', 'categoria']
    #colunas com link para editar
    list_display_links = ['id', 'nome']
    #colunas para filtro
    list_filter = ['preco', 'categoria', 'departamento']

    #campos adicionais customizados
    readonly_fields = ['pre_visualizar']
    def pre_visualizar(self, obj):
        if obj.imagem: # Verifica se o produto tem imagem salva
            return mark_safe(f'<img src="{obj.imagem.url}" width="130" height="130" />')
        return "Sem imagem" # O que aparece no painel se estiver vazio

admin.site.register(Produto, ProdutoAdmin)

admin.site.register(Categoria)

admin.site.register(Pedido)

admin.site.register(Departamento)

