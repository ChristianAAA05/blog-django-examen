from django.contrib import admin
from .models import Categoria, Post, Comentario


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'slug', 'creado']
    search_fields = ['nombre', 'descripcion']
    prepopulated_fields = {'slug': ('nombre',)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'estado', 'destacado', 'publicado', 'visitas']
    list_filter = ['estado', 'destacado', 'creado', 'publicado', 'categorias']
    search_fields = ['titulo', 'contenido']
    prepopulated_fields = {'slug': ('titulo',)}
    date_hierarchy = 'publicado'
    ordering = ['-publicado']
    filter_horizontal = ['categorias']
    raw_id_fields = ['autor']
    
    fieldsets = (
        ('Información básica', {
            'fields': ('titulo', 'slug', 'autor', 'extracto')
        }),
        ('Contenido', {
            'fields': ('contenido', 'imagen')
        }),
        ('Categorización', {
            'fields': ('categorias', 'estado', 'destacado')
        }),
        ('Fechas', {
            'fields': ('publicado',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ['get_autor_nombre', 'post', 'activo', 'creado']
    list_filter = ['activo', 'creado']
    search_fields = ['nombre', 'email', 'contenido']
    actions = ['activar_comentarios', 'desactivar_comentarios']
    raw_id_fields = ['post']
    
    def get_autor_nombre(self, obj):
        return obj.autor.username if obj.autor else obj.nombre
    get_autor_nombre.short_description = 'Autor'
    
    def activar_comentarios(self, request, queryset):
        queryset.update(activo=True)
    activar_comentarios.short_description = 'Activar comentarios seleccionados'
    
    def desactivar_comentarios(self, request, queryset):
        queryset.update(activo=False)
    desactivar_comentarios.short_description = 'Desactivar comentarios seleccionados'
