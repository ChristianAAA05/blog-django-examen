# Checklist de Despliegue

## ✅ Pre-Despliegue

### Configuración
- [x] Variables de entorno configuradas (SECRET_KEY, DEBUG, ALLOWED_HOSTS)
- [x] Base de datos configurada (PostgreSQL para producción)
- [x] Archivos estáticos configurados (Whitenoise)
- [x] MIDDLEWARE actualizado con Whitenoise
- [x] DEBUG=False en producción

### Archivos
- [x] requirements.txt creado y actualizado
- [x] runtime.txt con versión de Python
- [x] build.sh para comandos de construcción
- [x] Procfile para Gunicorn
- [x] render.yaml para configuración automática
- [x] .env.example con variables de ejemplo
- [x] .gitignore actualizado

### Seguridad
- [x] SECRET_KEY desde variable de entorno
- [x] DEBUG=False en producción
- [x] ALLOWED_HOSTS configurado
- [x] Base de datos sensible no en el código
- [x] Archivos .env en .gitignore

## ✅ Durante el Despliegue

### Render Setup
- [ ] Cuenta de Render creada
- [ ] Repositorio conectado a GitHub
- [ ] Blueprint aplicado (render.yaml)
- [ ] Variables de entorno verificadas
- [ ] Base de datos PostgreSQL creada
- [ ] Servicio web iniciado

### Primera Configuración
- [ ] Migraciones ejecutadas automáticamente
- [ ] Archivos estáticos recolectados
- [ ] Superusuario creado

## ✅ Post-Despliegue

### Verificación
- [ ] Aplicación accesible en URL de Render
- [ ] Panel de admin funciona
- [ ] Login/Logout funcionando
- [ ] CRUD de posts funciona
- [ ] CRUD de categorías funciona
- [ ] Comentarios funcionan
- [ ] Imágenes se cargan correctamente
- [ ] Búsqueda funciona
- [ ] Filtros funcionan

### Datos de Prueba
- [ ] Categorías creadas
- [ ] Posts de prueba publicados
- [ ] Comentarios de prueba
- [ ] Posts destacados configurados

### Optimización
- [ ] Archivos estáticos se sirven correctamente
- [ ] Imágenes se cargan
- [ ] Tiempo de respuesta aceptable
- [ ] Sin errores en logs

## 📝 Comandos Útiles

### Local
```bash
# Instalar dependencias de producción
pip install -r requirements.txt

# Probar con gunicorn localmente
gunicorn config.wsgi:application

# Recolectar estáticos
python manage.py collectstatic --no-input

# Crear superusuario
python manage.py createsuperuser
```

### Render Shell
```bash
# Acceder al shell
python manage.py shell

# Crear superusuario
python manage.py createsuperuser

# Ver usuarios
from django.contrib.auth.models import User
User.objects.all()

# Ver posts
from blog.models import Post
Post.objects.all()
```

## 🚨 Troubleshooting

### Error: "Application failed to respond"
- Revisar logs en Render Dashboard
- Verificar que Gunicorn está instalado
- Verificar Procfile

### Error: "Static files not found"
- Ejecutar collectstatic
- Verificar STATIC_ROOT
- Verificar Whitenoise en MIDDLEWARE

### Error: "Database error"
- Verificar DATABASE_URL
- Ejecutar migraciones
- Verificar que PostgreSQL está activo

### Error: "500 Internal Server Error"
- Revisar logs
- Verificar SECRET_KEY
- Verificar ALLOWED_HOSTS

## 📊 Métricas de Éxito

- ✅ Uptime: 99%+
- ✅ Tiempo de carga: < 3 segundos
- ✅ Sin errores críticos
- ✅ Todas las funcionalidades operativas

## 🔐 Seguridad Post-Despliegue

- [ ] Cambiar SECRET_KEY de producción
- [ ] Verificar HTTPS activo
- [ ] Configurar backups automáticos
- [ ] Monitorear logs regularmente
- [ ] Actualizar dependencias periódicamente

---

**Última actualización:** Diciembre 2025  
**Estado:** ✅ Listo para producción
