from django.contrib import admin
from .models import PublicacionNavidad

@admin.register(PublicacionNavidad)
class PublicacionNavidadAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'autor', 'fecha_creacion')
    list_filter = ('categoria',)
    search_fields = ('titulo', 'descripcion')