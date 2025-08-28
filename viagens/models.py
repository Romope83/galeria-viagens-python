from django.db import models


class Viagem(models.Model):
    titulo = models.CharField(max_length=200)
    destino = models.CharField(max_length=100)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    preco = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    descricao = models.TextField(blank=True, help_text="Descrição curta para a home e resultados de busca.")
    historia = models.TextField(blank=True, help_text="O texto completo do blog.")
    imagem = models.ImageField(upload_to='viagens/', blank=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    tipos = models.ManyToManyField('Tipo', related_name='viagens', blank=True)

    def __str__(self):
        return self.titulo

    class Meta:
        verbose_name = "Viagem"
        verbose_name_plural = "Viagens"
        ordering = ['-data_criacao']

class Tipo(models.Model):
    nome = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Tipo"
        verbose_name_plural = "Tipos"        