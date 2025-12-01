# Guía de Despliegue - Blog Django

Esta guía documenta el proceso de despliegue del proyecto en producción.

## Plataformas Soportadas

El proyecto está configurado para desplegarse en:
- **Render** (Recomendado - Gratis)
- **Railway**
- **Heroku**
- **PythonAnywhere**

## Archivos de Configuración

### 1. `requirements.txt`
Lista de dependencias de producción:
- Django 5.2.8
- Gunicorn (servidor WSGI)
- Whitenoise (archivos estáticos)
- psycopg2-binary (PostgreSQL)
- dj-database-url (configuración DB)

### 2. `runtime.txt`
Especifica la versión de Python: `3.12.3`

### 3. `build.sh`
Script de construcción que:
- Instala dependencias
- Recolecta archivos estáticos
- Ejecuta migraciones

### 4. `Procfile`
Define el comando para iniciar el servidor:
```
web: gunicorn config.wsgi:application
```

### 5. `render.yaml`
Configuración completa para Render (Blueprint)

## Despliegue en Render

### Opción 1: Usando render.yaml (Automático)

1. **Subir proyecto a GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Proyecto blog Django completo"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/blog-django.git
   git push -u origin main
   ```

2. **Crear cuenta en Render:**
   - Ve a https://render.com
   - Regístrate con GitHub

3. **Crear nuevo Blueprint:**
   - Click en "New +" → "Blueprint"
   - Selecciona tu repositorio
   - Render detectará automáticamente `render.yaml`
   - Click en "Apply"

4. **Configurar variables de entorno (automáticas):**
   - `SECRET_KEY` - Se genera automáticamente
   - `DEBUG` - False
   - `ALLOWED_HOSTS` - .onrender.com
   - `DATABASE_URL` - Se conecta automáticamente

### Opción 2: Manual

1. **Crear servicio Web:**
   - Click en "New +" → "Web Service"
   - Conecta tu repositorio
   - Configuración:
     - **Name:** blog-django
     - **Environment:** Python 3
     - **Build Command:** `./build.sh`
     - **Start Command:** `gunicorn config.wsgi:application`

2. **Crear base de datos PostgreSQL:**
   - Click en "New +" → "PostgreSQL"
   - **Name:** blog-django-db
   - **Plan:** Free

3. **Variables de entorno:**
   ```
   SECRET_KEY=genera-una-clave-secreta-nueva
   DEBUG=False
   ALLOWED_HOSTS=tu-app.onrender.com
   DATABASE_URL=postgresql://... (copiar de la DB)
   ```

4. **Deploy:**
   - Click en "Manual Deploy" → "Deploy latest commit"

## Configuración de Settings

El archivo `settings.py` está configurado para:

### Variables de Entorno:
```python
SECRET_KEY = os.environ.get('SECRET_KEY', 'clave-por-defecto')
DEBUG = os.environ.get('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost').split(',')
```

### Base de Datos:
- **Desarrollo:** SQLite
- **Producción:** PostgreSQL (desde `DATABASE_URL`)

### Archivos Estáticos:
- **Whitenoise** para servir archivos estáticos
- **CompressedManifestStaticFilesStorage** para optimización

## Post-Despliegue

### 1. Crear superusuario:
```bash
# En Render Shell
python manage.py createsuperuser
```

### 2. Verificar:
- Acceder a: `https://tu-app.onrender.com/`
- Admin: `https://tu-app.onrender.com/admin/`

### 3. Datos de prueba (opcional):
```bash
python manage.py shell
```
```python
from blog.models import Categoria, Post
from django.contrib.auth.models import User

# Crear usuario si no existe
user = User.objects.create_user('admin', 'admin@blog.com', 'password123')

# Crear categorías
cat1 = Categoria.objects.create(nombre='Tecnología', slug='tecnologia')
cat2 = Categoria.objects.create(nombre='Deportes', slug='deportes')

# Crear post
post = Post.objects.create(
    titulo='Mi primer post',
    slug='mi-primer-post',
    autor=user,
    contenido='Contenido del post...',
    estado='publicado'
)
post.categorias.add(cat1)
```

## Alternativas de Despliegue

### Railway
1. Conectar repo GitHub
2. Configurar variables de entorno
3. Railway detecta automáticamente Django

### Heroku
```bash
heroku create blog-django-app
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### PythonAnywhere
1. Subir código vía Git
2. Crear virtual environment
3. Configurar WSGI
4. Configurar archivos estáticos

## Mantenimiento

### Actualizar código:
```bash
git add .
git commit -m "Actualización"
git push
# Render redespliega automáticamente
```

### Ver logs:
En el dashboard de Render → Logs

### Backup de base de datos:
```bash
# Desde Render Dashboard
Database → Backups → Create backup
```

## Seguridad en Producción

✅ **Configurado:**
- SECRET_KEY desde variable de entorno
- DEBUG=False en producción
- ALLOWED_HOSTS configurado
- Whitenoise para archivos estáticos
- PostgreSQL en lugar de SQLite
- Gunicorn como servidor WSGI

⚠️ **Recomendaciones adicionales:**
- Usar HTTPS (Render lo proporciona gratis)
- Configurar CSRF_TRUSTED_ORIGINS si es necesario
- Limitar acceso al admin
- Configurar respaldos regulares

## Troubleshooting

### Error: "Application failed to respond"
- Verificar que `gunicorn` esté en requirements.txt
- Revisar logs para errores de migración
- Verificar variables de entorno

### Error: "Static files not found"
- Ejecutar: `python manage.py collectstatic`
- Verificar que Whitenoise esté en MIDDLEWARE

### Error: "Database connection failed"
- Verificar DATABASE_URL
- Confirmar que la base de datos está creada
- Revisar credenciales

## Recursos

- [Documentación de Render](https://render.com/docs)
- [Despliegue Django oficial](https://docs.djangoproject.com/en/5.2/howto/deployment/)
- [Gunicorn](https://gunicorn.org/)
- [Whitenoise](http://whitenoise.evans.io/)

---

**Proyecto:** Blog Django - Examen Christian  
**Fecha:** Diciembre 2025  
**Estado:** ✅ Listo para despliegue
