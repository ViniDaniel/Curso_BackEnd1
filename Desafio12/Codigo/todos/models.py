from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Personagem(models.Model):
    nome_do_personagem = models.CharField(max_length=200, blank=False, null=False)
    
    usuarios = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    
    ATRIBUTOS = [
        ("INT", "Inteligência"),
        ("FOR", "Força"),
        ("AGI", "Agilidade")
    ]
    
    selecionar_atributos = models.CharField(
        max_length=3,
        choices=ATRIBUTOS
    )
    
    inteligencia = models.IntegerField(default=0)
    forca = models.IntegerField(default=0)
    agilidade = models.IntegerField(default=0)
    
    

