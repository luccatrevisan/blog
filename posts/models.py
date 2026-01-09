from django.db import models

class Postagem(models.Model):
        #adicionar: categoria de postagem (dependendo do conteúdo do blog) e link?
    titulo = models.CharField(max_length=150, null=False, blank=False)
    data_postagem = models.DateTimeField(auto_now_add=True)
    conteudo = models.TextField(null=False, blank=False)
    midia = models.ImageField(upload_to='fotos/%Y/%m/%d', blank=True)

    def __str__(self):
        return self.titulo