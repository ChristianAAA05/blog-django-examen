# Proyecto Blog Django - Examen Christian

Sistema de blog completo con funcionalidad CRUD desarrollado con Django 5.2.

## Características

### ✅ Modelos Implementados

1. **Categoria**
   - Nombre, slug, descripción
   - Relación Many-to-Many con Post

2. **Post**
   - Título, slug, contenido, extracto
   - Autor (ForeignKey a User)
   - Imagen, estado, destacado
   - Múltiples categorías
   - Contador de visitas

3. **Comentario**
   - Relación con Post y User (opcional)
   - Soporte para comentarios anónimos
   - Moderación con campo "activo"

### ✅ CRUD Completo

**Posts:**
- ✅ Crear (requiere autenticación)
- ✅ Leer (lista y detalle)
- ✅ Actualizar (requiere autenticación)
- ✅ Eliminar (requiere autenticación)

**Categorías:**
- ✅ Crear (requiere autenticación)
- ✅ Leer (lista y detalle)
- ✅ Actualizar (requiere autenticación)
- ✅ Eliminar (requiere autenticación)

**Comentarios:**
- ✅ Crear (usuarios anónimos y autenticados)
- ✅ Moderación vía Django Admin

### ✅ Funcionalidades Adicionales

- 🔍 Búsqueda de posts
- 🏷️ Filtrado por categorías
- ⭐ Posts destacados
- 👁️ Contador de visitas
- 📄 Paginación
- 🎨 UI moderna con Bootstrap 5
- 📱 Diseño responsive

## Instalación

### Desarrollo Local

#### Requisitos
- Python 3.12+
- uv (instalado)

#### Pasos

1. **Clonar/navegar al proyecto:**
```bash
cd "/home/christian/Examen py/ExamenChristian"
```

2. **Las dependencias ya están instaladas con uv:**
```bash
$HOME/.local/bin/uv sync
```

3. **Crear superusuario:**
```bash
$HOME/.local/bin/uv run python manage.py createsuperuser
```

4. **Ejecutar servidor:**
```bash
$HOME/.local/bin/uv run python manage.py runserver
```

### Despliegue en Producción

Ver documentación completa en [`DESPLIEGUE.md`](DESPLIEGUE.md)

#### Verificar configuración:
```bash
python3 verificar_despliegue.py
```

#### Pasos rápidos (Render):
1. Subir a GitHub
2. Conectar repo en Render
3. Aplicar Blueprint (`render.yaml`)
4. Deploy automático

**Archivos de despliegue incluidos:**
- ✅ `requirements.txt` - Dependencias
- ✅ `runtime.txt` - Python 3.12.3
- ✅ `build.sh` - Script de construcción
- ✅ `Procfile` - Comando de inicio
- ✅ `render.yaml` - Configuración automática
- ✅ `verificar_despliegue.py` - Verificación pre-deploy

## Uso

### Acceso al Sistema

- **Frontend:** http://127.0.0.1:8000/
- **Admin:** http://127.0.0.1:8000/admin/

### URLs Principales

```
/                                    - Lista de posts
/post/<slug>/                        - Detalle del post
/post/crear/                         - Crear post (auth)
/post/<slug>/editar/                 - Editar post (auth)
/post/<slug>/eliminar/               - Eliminar post (auth)

/categorias/                         - Lista de categorías
/categoria/<slug>/                   - Posts por categoría
/categoria/crear/                    - Crear categoría (auth)
/categoria/<slug>/editar/            - Editar categoría (auth)
/categoria/<slug>/eliminar/          - Eliminar categoría (auth)

/post/<slug>/comentar/               - Crear comentario
```

## Estructura del Proyecto

```
ExamenChristian/
├── config/              # Configuración Django
├── blog/                # App principal
│   ├── models.py        # Modelos
│   ├── views.py         # Vistas CRUD
│   ├── forms.py         # Formularios
│   ├── urls.py          # URLs
│   ├── admin.py         # Configuración admin
│   └── templates/       # Templates
│       └── blog/
│           ├── base.html
│           ├── post_*.html
│           └── categoria_*.html
├── diagramas/           # Diagramas UML (.pu)
│   ├── diagrama_clases.pu
│   ├── diagrama_er.pu
│   └── diagrama_casos_uso.pu
├── media/               # Uploads (imágenes)
├── pyproject.toml       # Dependencias
└── manage.py
```

## Tecnologías

- **Backend:** Django 5.2.8
- **Frontend:** Bootstrap 5.3, Bootstrap Icons
- **Base de Datos:** SQLite3
- **Gestión de Paquetes:** uv
- **Imágenes:** Pillow 12.0.0

## Diagramas

Los diagramas UML están disponibles en la carpeta `diagramas/`:
- Diagrama de Clases
- Diagrama Entidad-Relación
- Diagrama de Casos de Uso

Para visualizarlos, usa http://www.plantuml.com/plantuml/uml/

## Evaluación

### ✅ Creación del proyecto (10 puntos)
- Configuración inicial completa
- Estructura del proyecto Django
- Entorno virtual con uv
- Migraciones aplicadas

### ✅ Modelado (10 puntos)
- 3 modelos con relaciones
- ForeignKey (User → Post, Post → Comentario)
- ManyToManyField (Post ↔ Categoria)
- Métodos personalizados
- Admin configurado

### ✅ Despliegue (10 puntos)
- Configuración de producción con variables de entorno
- Soporte para PostgreSQL y SQLite
- Whitenoise para archivos estáticos
- Gunicorn como servidor WSGI
- Scripts de build automatizados
- Configuración para Render (render.yaml)
- Documentación completa de despliegue

### 🔄 Pruebas (5 puntos)
- Pendiente

## Autor

Christian - Examen Python/Django
