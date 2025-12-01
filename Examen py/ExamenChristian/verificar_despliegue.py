#!/usr/bin/env python3
"""
Script para verificar que el proyecto está listo para despliegue
"""

import os
import sys
from pathlib import Path

def check_file(file_path, description):
    """Verifica si un archivo existe"""
    if Path(file_path).exists():
        print(f"✅ {description}: {file_path}")
        return True
    else:
        print(f"❌ {description}: {file_path} NO ENCONTRADO")
        return False

def check_content(file_path, content, description):
    """Verifica si un archivo contiene cierto contenido"""
    try:
        with open(file_path, 'r') as f:
            file_content = f.read()
            if content in file_content:
                print(f"✅ {description}")
                return True
            else:
                print(f"❌ {description}")
                return False
    except FileNotFoundError:
        print(f"❌ Archivo no encontrado: {file_path}")
        return False

def main():
    print("=" * 60)
    print("🔍 VERIFICACIÓN DE CONFIGURACIÓN DE DESPLIEGUE")
    print("=" * 60)
    print()
    
    all_ok = True
    
    # 1. Archivos necesarios
    print("📁 ARCHIVOS DE DESPLIEGUE:")
    all_ok &= check_file("requirements.txt", "Requirements")
    all_ok &= check_file("runtime.txt", "Runtime")
    all_ok &= check_file("build.sh", "Build script")
    all_ok &= check_file("Procfile", "Procfile")
    all_ok &= check_file("render.yaml", "Render config")
    all_ok &= check_file(".env.example", "Env example")
    print()
    
    # 2. Settings.py
    print("⚙️  CONFIGURACIÓN DE SETTINGS:")
    settings_path = "config/settings.py"
    all_ok &= check_content(settings_path, "import os", "Import os")
    all_ok &= check_content(settings_path, "import dj_database_url", "Import dj_database_url")
    all_ok &= check_content(settings_path, "os.environ.get('SECRET_KEY'", "SECRET_KEY desde env")
    all_ok &= check_content(settings_path, "os.environ.get('DEBUG'", "DEBUG desde env")
    all_ok &= check_content(settings_path, "os.environ.get('ALLOWED_HOSTS'", "ALLOWED_HOSTS desde env")
    all_ok &= check_content(settings_path, "whitenoise", "Whitenoise configurado")
    all_ok &= check_content(settings_path, "dj_database_url", "Database URL configurado")
    print()
    
    # 3. Requirements.txt
    print("📦 DEPENDENCIAS:")
    req_path = "requirements.txt"
    all_ok &= check_content(req_path, "Django", "Django")
    all_ok &= check_content(req_path, "gunicorn", "Gunicorn")
    all_ok &= check_content(req_path, "whitenoise", "Whitenoise")
    all_ok &= check_content(req_path, "psycopg2", "PostgreSQL driver")
    all_ok &= check_content(req_path, "dj-database-url", "DJ Database URL")
    print()
    
    # 4. Middleware
    print("🔧 MIDDLEWARE:")
    all_ok &= check_content(settings_path, "whitenoise.middleware.WhiteNoiseMiddleware", 
                           "Whitenoise middleware")
    print()
    
    # 5. Gitignore
    print("🔒 SEGURIDAD:")
    all_ok &= check_content(".gitignore", ".env", ".env en gitignore")
    all_ok &= check_content(".gitignore", "db.sqlite3", "db.sqlite3 en gitignore")
    all_ok &= check_content(".gitignore", "/staticfiles", "staticfiles en gitignore")
    print()
    
    # 6. Build script
    print("🏗️  BUILD SCRIPT:")
    all_ok &= check_content("build.sh", "pip install", "Install dependencies")
    all_ok &= check_content("build.sh", "collectstatic", "Collect static")
    all_ok &= check_content("build.sh", "migrate", "Run migrations")
    print()
    
    # Resultado final
    print("=" * 60)
    if all_ok:
        print("✅ PROYECTO LISTO PARA DESPLIEGUE")
        print()
        print("📝 Próximos pasos:")
        print("1. Subir a GitHub: git push")
        print("2. Conectar con Render")
        print("3. Aplicar Blueprint (render.yaml)")
        print("4. Verificar variables de entorno")
        print("5. Deploy!")
        return 0
    else:
        print("❌ PROYECTO NO ESTÁ LISTO")
        print()
        print("Revisa los errores marcados con ❌ arriba")
        return 1

if __name__ == "__main__":
    sys.exit(main())
