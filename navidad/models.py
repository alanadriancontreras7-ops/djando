from django.db import models
from django.contrib.auth.models import User

class PublicacionNavidad(models.Model):
    CATEGORIAS = [
        ('Tradición', 'Tradición'),
        ('Gastronomía', 'Gastronomía'),
        ('Postres', 'Postres'),
        ('festivos','dias festivos ')
    ]

    titulo = models.CharField(max_length=120)
    categoria = models.CharField(max_length=30, choices=CATEGORIAS, default='Tradición')
    descripcion = models.TextField()
    imagen_url = models.URLField(help_text="Pega aquí el enlace de la imagen")
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} ({self.categoria})"