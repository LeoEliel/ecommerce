from django.db import models

# Create your models here.

class Categoria(models.Model):
    nome = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True)

    class Meta:
        verbose_name = 'categoria'
        verbose_name_plural = 'categorias'

    def __str__(self):
        return self.nome
    
class Produto(models.Model):
    categoria = models.ForeignKey(Categoria, related_name='produtos', on_delete=models.CASCADE)
    nome = models.CharField(max_length=255)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_estoque = models.IntegerField(default=0)
    esgotado = models.BooleanField(default=False)
    criado_em = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']
    
    def __str__(self):
        return self.nome