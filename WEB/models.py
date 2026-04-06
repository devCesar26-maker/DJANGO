from django.db import models
from django.contrib.auth.models import User

class Dados(models.Model):

    texto=models.CharField(max_length=200)
    data_added=models.DateTimeField(auto_now_add=True)
    owner=models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.texto
    

class Entry(models.Model):
    dados=models.ForeignKey(Dados, on_delete=models.CASCADE)
    texto=models.TextField()
    data_added=models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural='entries'

    def __str__(self):
        return self.texto[:50]+'...'
    


