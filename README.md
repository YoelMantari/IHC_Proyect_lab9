# TRADUCTOR DE LENGUAJE DE SEÑAS - CHATBOT ESPECIALIZADO

## Descripción del Proyecto

Esta es una aplicación de chatbot educativo especializado construida con Streamlit que utiliza la API de Groq para generar respuestas conversacionales. El proyecto está enfocado en el tema de "Traductor de Lenguaje de Señas" y ofrece tres especializaciones educativas.

## Ejercicios Implementados

### 1. QUIZ DE MEDICINA

**Funcionalidad:** Crear quizzes interactivos sobre tópicos médicos

- Genera exactamente 5 opciones de respuesta múltiple (A, B, C, D, E)
- Califica las respuestas como VALIDA o INVALIDA
- Proporciona explicaciones médicas detalladas
- **Modelo recomendado:** llama-3.1-70b-versatile (el mejor disponible en Groq)

**Ejemplos para probar (3 requeridos):**

1. `Diabetes tipo 2`
2. `Hipertension arterial`
3. `Insuficiencia cardiaca`

### 2. TUTOR DE PROGRAMACIÓN C++/PYTHON

**Funcionalidad:** Crear preguntas educativas sobre programación

- Genera preguntas técnicas con 4-5 opciones de respuesta
- Explica conceptos con ejemplos de código
- Proporciona tutorías interactivas en español

**Ejemplos para probar (4 requeridos):**

1. `¿Qué es un puntero en C++?`
2. `Diferencias entre listas y tuplas en Python`
3. `¿Cómo funcionan los bucles for en C++?`
4. `Manejo de excepciones en Python`

### 3. PROFESOR DE IDIOMAS EXTRANJEROS

**Funcionalidad:** Enseñar gramática de idiomas extranjeros (no inglés)

- Explica expresiones gramaticales en idiomas como francés, alemán, italiano
- Proporciona ejercicios interactivos
- Mantiene conversaciones educativas para enseñar gramática

**Ejemplo para probar:**

- `Enseñame el uso del subjuntivo en francés`

## Personalización Implementada

### Logo y Diseño

- Header personalizado con tema de "Traductor de Lenguaje de Señas"
- Interfaz gráfica mejorada sin emojis (como solicitado)
- Colores temáticos y diseño profesional

### Prompts del Sistema Especializados

Cada especialización tiene un prompt optimizado:

**Medicina:**

```
Eres un especialista médico que crea quizzes educativos en español.
Cuando el usuario mencione un tópico médico, genera exactamente 5 opciones de respuesta múltiple...
```

**Programación:**

```
Eres un experto tutor en programación de C++ y Python que responde en español...
```

**Idiomas:**

```
Eres un profesor nativo de idiomas extranjeros (excepto inglés) que enseña en español...
```

## Requisitos previos

- Python 3.8 o superior
- Cuenta en Groq.com con API key
- Windows PowerShell (para los scripts)

## Configuración e Instalación

### 1. Configurar API Key

```python
# En apikey.py
groq_apikey = "gsk_tu_api_key_de_groq_aqui"
```

### 2. Ejecutar la aplicación

**Opción 1 - Script automático (recomendado):**

```powershell
.\run_app.ps1
```

**Opción 2 - Manual:**

```powershell
# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Ejecutar aplicación
streamlit run app.py
```

## Instrucciones para Screenshots

### Para el Reporte:

1. **Quiz de Medicina (3 ejemplos):**

   - Seleccionar "Quiz de Medicina" en el sidebar
   - Probar: "Diabetes tipo 2", "Hipertension arterial", "Insuficiencia cardiaca"
   - Después de recibir las opciones, responder con una letra (A, B, C, D, E)
   - Capturar screenshot de la pregunta Y de la calificación

2. **Tutor de Programación (4 ejemplos):**

   - Seleccionar "Tutor de Programación C++/Python"
   - Probar los 4 ejemplos listados arriba
   - Capturar screenshot de cada pregunta con sus opciones

3. **Profesor de Idiomas (1 conversación):**
   - Seleccionar "Profesor de Idiomas Extranjeros"
   - Iniciar con "Enseñame el uso del subjuntivo en francés"
   - Continuar la conversación con preguntas de seguimiento
   - Capturar screenshots de la conversación completa

## URLs de Acceso

Una vez ejecutada la aplicación:

- **Local:** http://localhost:8501 o http://localhost:8502
- **Red:** http://192.168.0.140:8501 o http://192.168.0.140:8502

## Características Técnicas

- ✅ Respuestas en español (como solicitado)
- ✅ Sin emojis en el código (como solicitado)
- ✅ Mejor modelo disponible: llama-3.1-70b-versatile
- ✅ Prompts del sistema especializados
- ✅ Interfaz personalizada para el proyecto
- ✅ Memoria conversacional configurable
- ✅ Historial de chat

## Archivos del Proyecto

```
lab09-groq-streamlit-chat-v4/
├── app.py                    # Aplicación principal especializada
├── app01.py                  # Copia de app.py (requerimiento)
├── apikey.py                 # Configuración de API key
├── requirements.txt          # Dependencias
├── run_app.ps1              # Script de ejecución automatizado
├── ejemplos_para_probar.md  # Ejemplos específicos para testing
├── README.md                # Esta documentación
└── venv/                    # Entorno virtual
```

## Estado del Proyecto

✅ **COMPLETAMENTE FUNCIONAL** - Listo para presentar screenshots y demo
