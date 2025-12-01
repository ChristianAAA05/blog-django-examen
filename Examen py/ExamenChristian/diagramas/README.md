# Diagramas del Proyecto Blog

Este directorio contiene los diagramas UML en formato PlantUML (.pu) del proyecto.

## Archivos

### 1. `diagrama_clases.pu`
Diagrama de clases mostrando:
- Modelos: User, Categoria, Post, Comentario
- Atributos de cada clase
- Métodos principales
- Relaciones entre clases (ForeignKey, ManyToMany)

### 2. `diagrama_er.pu`
Diagrama Entidad-Relación mostrando:
- Estructura de base de datos
- Campos con tipos de datos
- Claves primarias (PK) y foráneas (FK)
- Tabla intermedia para relación Many-to-Many
- Índices

### 3. `diagrama_casos_uso.pu`
Diagrama de casos de uso mostrando:
- Actores: Usuario Anónimo, Usuario Registrado, Administrador
- Casos de uso principales del sistema
- Relaciones entre actores y funcionalidades

## Cómo visualizar

### Opción 1: Online
1. Ve a http://www.plantuml.com/plantuml/uml/
2. Copia el contenido del archivo .pu
3. Visualiza el diagrama

### Opción 2: VS Code
Instala la extensión "PlantUML" y abre los archivos .pu

### Opción 3: Generar imágenes
```bash
# Instalar PlantUML
sudo apt install plantuml

# Generar PNG
plantuml diagrama_clases.pu
plantuml diagrama_er.pu
plantuml diagrama_casos_uso.pu
```

## Relaciones del Modelo

### User → Post (1:N)
Un usuario puede crear múltiples posts

### User → Comentario (1:N)
Un usuario puede escribir múltiples comentarios

### Post → Comentario (1:N)
Un post puede tener múltiples comentarios

### Post ↔ Categoria (N:M)
Un post puede tener varias categorías y una categoría puede estar en varios posts
