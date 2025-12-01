from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # URLs de Posts
    path('', views.PostListView.as_view(), name='post_list'),
    path('post/crear/', views.PostCreateView.as_view(), name='post_create'),  # Específica primero
    path('post/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),  # Dinámica después
    path('post/<slug:slug>/editar/', views.PostUpdateView.as_view(), name='post_update'),
    path('post/<slug:slug>/eliminar/', views.PostDeleteView.as_view(), name='post_delete'),
    path('post/<slug:post_slug>/comentar/', views.comentario_create, name='comentario_create'),
    
    # URLs de Categorías
    path('categorias/', views.CategoriaListView.as_view(), name='categoria_list'),
    path('categoria/crear/', views.CategoriaCreateView.as_view(), name='categoria_create'),  # Específica primero
    path('categoria/<slug:slug>/', views.CategoriaDetailView.as_view(), name='categoria_detail'),  # Dinámica después
    path('categoria/<slug:slug>/editar/', views.CategoriaUpdateView.as_view(), name='categoria_update'),
    path('categoria/<slug:slug>/eliminar/', views.CategoriaDeleteView.as_view(), name='categoria_delete'),
]
