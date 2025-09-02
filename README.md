# Sistema Experto de Recomendación de Libros

Este es un sistema experto basado en reglas que recomienda libros según las preferencias del usuario.

## Requisitos Previos

- Python 3.13 o superior
- Homebrew (para macOS)

## Instalación

1. **Instalar tkinter (solo en macOS):**
   ```bash
   brew install python-tk
   ```

2. **Crear entorno virtual:**
   ```bash
   python3 -m venv venv
   ```

3. **Activar entorno virtual:**
   ```bash
   source venv/bin/activate
   ```

4. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. **Activar el entorno virtual (si no está activado):**
   ```bash
   source venv/bin/activate
   ```

2. **Ejecutar el programa:**
   ```bash
   python se_quiz.py
   ```

3. **Usar la interfaz gráfica:**
   - Selecciona tu edad
   - Elige tu gusto literario
   - Configura las opciones específicas según tu elección
   - Selecciona tu estado emocional
   - Haz clic en "Obtener Recomendación"

## Características

- Sistema experto basado en reglas CLIPS
- Interfaz gráfica con Tkinter
- Recomendaciones personalizadas según:
  - Edad del usuario
  - Gustos literarios (aventura, romance, misterio, ciencia ficción, fantasía, ficción histórica)
  - Estado emocional
  - Preferencias específicas por género

## Tecnologías Utilizadas

- **Python 3.13**
- **CLIPS (clipspy)**: Motor de reglas
- **Tkinter**: Interfaz gráfica
