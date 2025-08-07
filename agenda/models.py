from django.db import models

# Create your models here.

class Produto(models.Model):
    nome = models.CharField(max_length=150)
    estoque = models.IntegerField()

    def __str__(self):
        return f'{self.nome} - {self.estoque}'
    
    @classmethod
    def novo(cls, nome, estoque):
        return cls.objects.create(nome=nome, estoque=estoque)
    
    @classmethod
    def deletar(cls, id):
        cls.objects.filter(id=id).delete()

    @classmethod
    def listar(cls):
        return cls.objects.all()
    
    @classmethod
    def vender(cls, id):
        return cls.objects.filter(id=id)