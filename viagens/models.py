from django.db import models

# Create your models here.
class Viagem(models.Model):
    titulo = models.CharField(max_length=200)
    destino = models.CharField(max_length=100)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    preco = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    descricao = models.TextField(blank=True)
    imagem = models.ImageField(upload_to='viagens/', blank=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Viagem"
        verbose_name_plural = "Viagens"
        ordering = ['-data_criacao']