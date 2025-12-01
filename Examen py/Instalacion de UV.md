# Instalación de UV

## Método 1: Usando `pip`

```bash
pip install uv
```

## Método 2: Usando `pipx` (recomendado)

```bash
pipx install uv
```

## Método 3: Usando el instalador oficial

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Verificación

```bash
uv --version
```

## Configuración inicial

```bash
uv venv <-- Crea un entorno virtual
uv init mi-proyecto <-- Esto crea una estructura básica del proyecto
cd mi-proyecto <-- Cambia al directorio del proyecto
uv sync <-- Instala las dependencias
uv pip install <paquete> <-- Instala un paquete específico
uv pip list <-- Muestra los paquetes instalados
uv run python main.py <-- Ejecuta el script principal
uv help <-- Muestra la ayuda de UV
```

## Verificación adicional

Puedes verificar que todo funciona correctamente ejecutando:
```bash
uv --version
```
