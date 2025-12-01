from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Categoria(models.Model):
    """Categorías para clasificar los posts del blog"""
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    slug = models.SlugField(max_length=100, unique=True)
    creado = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class Post(models.Model):
    """Modelo principal para los artículos del blog"""
    ESTADO_CHOICES = [
        ('borrador', 'Borrador'),
        ('publicado', 'Publicado'),
        ('archivado', 'Archivado'),
    ]
    
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    contenido = models.TextField()
    extracto = models.TextField(max_length=300, blank=True, help_text='Resumen corto del post')
    categorias = models.ManyToManyField(Categoria, related_name='posts', blank=True)
    imagen = models.ImageField(upload_to='blog/imagenes/', blank=True, null=True)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='publicado')
    destacado = models.BooleanField(default=False, help_text='Marcar como artículo destacado')
    visitas = models.PositiveIntegerField(default=0)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)
    publicado = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        ordering = ['-publicado']
        indexes = [
            models.Index(fields=['-publicado']),
            models.Index(fields=['slug']),
        ]
    
    def __str__(self):
        return self.titulo
    
    def get_comentarios_count(self):
        """Retorna el número de comentarios del post"""
        return self.comentarios.filter(activo=True).count()


class Comentario(models.Model):
    """Comentarios en los posts del blog"""
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios')
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comentarios', null=True, blank=True)
    nombre = models.CharField(max_length=100, blank=True, help_text='Nombre si no está registrado')
    email = models.EmailField(blank=True)
    contenido = models.TextField()
    activo = models.BooleanField(default=True, help_text='Desactivar comentarios inapropiados')
    creado = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Comentario'
        verbose_name_plural = 'Comentarios'
        ordering = ['-creado']
    
    def __str__(self):
        autor_nombre = self.autor.username if self.autor else self.nombre
        return f'Comentario de {autor_nombre} en {self.post.titulo}'
