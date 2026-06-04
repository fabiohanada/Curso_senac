from django.db import models

#pode usar uma categoria um para muitos
class Categoria(models.Model):
    nome = models.CharField(max_length=30)
    
    def __str__(self):
        return self.nome
    
class Pedido(models.Model):
    numero_pedido = models.CharField(max_length=50, verbose_name="Numero do Pedido")
    
    def __str__(self):
        return self.numero_pedido

#pode usar varios departamentos muitos para muitos
class Departamento(models.Model):
    departamento = models.CharField(max_length=50)
    
    def __str__(self):
        return self.departamento

# Create your models here.
class Produto(models.Model):
    
    #lista de cores
    CORES = [
        ('UNICO', 'Único'),
        ('AZUL', 'Azul'),
        ('VERDE', 'Verde'),
        ('VERMELHO', 'Vermelho'),
    ]
    
    nome = models.CharField(max_length=50)
    descricao = models.TextField(max_length=800, verbose_name="Descrição")
    codigo_barras = models.CharField(max_length=13, verbose_name="Cód. de Barras", null=True, blank=True)
    cor = models.CharField(max_length=50, choices=CORES, default="UNICO")
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL ,null=True)
    departamento = models.ManyToManyField(Departamento, blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preço")
    estoque = models.IntegerField()
    lancamento = models.BooleanField(verbose_name="Lançamento")
    data_criacao = models.DateField(auto_now_add=True, verbose_name="Data de criação")
    imagem = models.ImageField(upload_to='Produtos/', null=True, blank=True)

    #toda vez que listar nome retornar o nome dele 
    def __str__(self):
        return self.nome
    


    
