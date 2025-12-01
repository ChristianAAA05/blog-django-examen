from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Post, Categoria, Comentario
from .forms import PostForm, CategoriaForm, ComentarioForm


# ========== VISTAS DE POST ==========

class PostListView(ListView):
    """Lista de posts publicados"""
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Post.objects.filter(estado='publicado').select_related('autor').prefetch_related('categorias')
        
        # Búsqueda
        search = self.request.GET.get('q')
        if search:
            queryset = queryset.filter(
                Q(titulo__icontains=search) | 
                Q(contenido__icontains=search) |
                Q(extracto__icontains=search)
            )
        
        # Filtro por categoría
        categoria_slug = self.request.GET.get('categoria')
        if categoria_slug:
            queryset = queryset.filter(categorias__slug=categoria_slug)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categorias'] = Categoria.objects.all()
        context['destacados'] = Post.objects.filter(estado='publicado', destacado=True)[:3]
        return context


class PostDetailView(DetailView):
    """Detalle de un post"""
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    slug_field = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comentarios'] = self.object.comentarios.filter(activo=True).select_related('autor')
        context['form'] = ComentarioForm()
        
        # Incrementar visitas
        self.object.visitas += 1
        self.object.save(update_fields=['visitas'])
        
        return context


class PostCreateView(LoginRequiredMixin, CreateView):
    """Crear nuevo post"""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    success_url = reverse_lazy('blog:post_list')
    
    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UpdateView):
    """Editar post existente"""
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    slug_field = 'slug'
    
    def get_success_url(self):
        return reverse_lazy('blog:post_detail', kwargs={'slug': self.object.slug})


class PostDeleteView(LoginRequiredMixin, DeleteView):
    """Eliminar post"""
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:post_list')
    slug_field = 'slug'


# ========== VISTAS DE CATEGORÍA ==========

class CategoriaListView(ListView):
    """Lista de categorías"""
    model = Categoria
    template_name = 'blog/categoria_list.html'
    context_object_name = 'categorias'


class CategoriaDetailView(DetailView):
    """Detalle de categoría con sus posts"""
    model = Categoria
    template_name = 'blog/categoria_detail.html'
    context_object_name = 'categoria'
    slug_field = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['posts'] = self.object.posts.filter(estado='publicado')
        return context


class CategoriaCreateView(LoginRequiredMixin, CreateView):
    """Crear nueva categoría"""
    model = Categoria
    form_class = CategoriaForm
    template_name = 'blog/categoria_form.html'
    success_url = reverse_lazy('blog:categoria_list')


class CategoriaUpdateView(LoginRequiredMixin, UpdateView):
    """Editar categoría"""
    model = Categoria
    form_class = CategoriaForm
    template_name = 'blog/categoria_form.html'
    slug_field = 'slug'
    success_url = reverse_lazy('blog:categoria_list')


class CategoriaDeleteView(LoginRequiredMixin, DeleteView):
    """Eliminar categoría"""
    model = Categoria
    template_name = 'blog/categoria_confirm_delete.html'
    success_url = reverse_lazy('blog:categoria_list')
    slug_field = 'slug'


# ========== VISTA DE COMENTARIO ==========

def comentario_create(request, post_slug):
    """Crear comentario en un post"""
    post = get_object_or_404(Post, slug=post_slug, estado='publicado')
    
    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.post = post
            if request.user.is_authenticated:
                comentario.autor = request.user
            comentario.save()
            return redirect('blog:post_detail', slug=post_slug)
    
    return redirect('blog:post_detail', slug=post_slug)
