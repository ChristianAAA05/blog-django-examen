# Cómo Visualizar los Diagramas UML

Los diagramas están en formato PlantUML (.pu). Aquí tienes varias formas de visualizarlos:

## 🌐 Opción 1: Online (Más Fácil)

### PlantUML Web Server
1. Ve a: http://www.plantuml.com/plantuml/uml/
2. Copia el contenido del archivo `.pu`
3. Pégalo en el editor
4. ¡Visualiza!

**URLs directas:**
- Diagrama de Clases: Copia contenido de `diagrama_clases.pu`
- Diagrama ER: Copia contenido de `diagrama_er.pu`
- Casos de Uso: Copia contenido de `diagrama_casos_uso.pu`

### PlantText (Alternativa)
- https://www.planttext.com/

## 💻 Opción 2: Instalación Local

### Instalar Graphviz
```bash
sudo apt-get update
sudo apt-get install graphviz plantuml
```

### Generar imágenes PNG
```bash
cd diagramas
plantuml diagrama_clases.pu
plantuml diagrama_er.pu
plantuml diagrama_casos_uso.pu
```

Esto creará archivos `.png` que puedes abrir con cualquier visor de imágenes.

## 🔌 Opción 3: Extensión de VS Code

### PlantUML Extension
1. Instala la extensión "PlantUML" en VS Code/Windsurf
2. Abre un archivo `.pu`
3. Presiona `Alt+D` para preview
4. O click derecho → "PlantUML: Preview Current Diagram"

**Ventajas:**
- Preview en tiempo real
- Exportar a PNG, SVG, PDF
- Auto-completado

## 📱 Opción 4: Aplicaciones

### Linux
```bash
# Visual Paradigm (gratis para uso educativo)
# ArgoUML
# StarUML (parcialmente gratis)
```

### Web Apps
- https://plantuml.com/
- https://www.planttext.com/
- https://liveuml.com/

## 📄 Archivos Incluidos

### 1. diagrama_clases.pu
**Muestra:**
- Modelo Categoria
- Modelo Post
- Modelo Comentario
- Modelo User (Django)
- Relaciones entre modelos

### 2. diagrama_er.pu
**Muestra:**
- Estructura de base de datos
- Campos con tipos
- Claves primarias y foráneas
- Tabla intermedia Post_Categoria
- Índices

### 3. diagrama_casos_uso.pu
**Muestra:**
- Actor: Usuario Anónimo
- Actor: Usuario Registrado
- Actor: Administrador
- Casos de uso del sistema

## 🎨 Ejemplo de Visualización Online

**Pasos detallados:**

1. Abre: http://www.plantuml.com/plantuml/uml/

2. Borra el contenido del editor

3. Copia TODO el contenido de `diagrama_clases.pu` (desde @startuml hasta @enduml)

4. Pégalo en el editor

5. ¡El diagrama aparecerá automáticamente!

6. Para descargar: Click derecho en la imagen → "Guardar imagen como..."

## 🔧 Solución de Problemas

### Error: "Cannot run program dot"
- **Causa:** Falta Graphviz
- **Solución:** `sudo apt-get install graphviz`

### Error: "Cannot find PlantUML"
- **Causa:** PlantUML no instalado
- **Solución:** `sudo apt-get install plantuml`
- **Alternativa:** Usar versión online

### Preview no funciona en VS Code
- Verifica que la extensión PlantUML esté instalada
- Reinicia VS Code
- Verifica que Java esté instalado

## 📊 Comparación de Opciones

| Método | Pros | Contras |
|--------|------|---------|
| **Online** | ✅ Sin instalación<br>✅ Inmediato | ❌ Requiere internet |
| **Local** | ✅ Offline<br>✅ Más rápido | ❌ Instalación requerida |
| **VS Code** | ✅ Integrado<br>✅ Preview | ❌ Requiere extensión |

## 🎯 Recomendación

**Para evaluar el examen:** Usa la opción online (más rápida y sin instalación)

**Para desarrollo continuo:** Instala local + extensión VS Code

---

**Nota:** Los archivos `.pu` son texto plano. Puedes abrirlos con cualquier editor para ver el código PlantUML.
