# Script para ejecutar la aplicación especializada de Traductor de Lenguaje de Señas

Write-Host "=== TRADUCTOR DE LENGUAJE DE SEÑAS - CHATBOT ESPECIALIZADO ===" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Cyan

# Verificar si existe el entorno virtual
if (-not (Test-Path "venv")) {
    Write-Host "Creando entorno virtual..." -ForegroundColor Yellow
    python -m venv venv
}

# Activar entorno virtual
Write-Host "Activando entorno virtual..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Verificar si existe requirements.txt
if (Test-Path "requirements.txt") {
    Write-Host "Instalando dependencias..." -ForegroundColor Yellow
    pip install -r requirements.txt
} else {
    Write-Host "Instalando dependencias individuales..." -ForegroundColor Yellow
    pip install streamlit langchain langchain-groq groq langchain-core
}

# Verificar si existe apikey.py
if (-not (Test-Path "apikey.py")) {
    Write-Host "ERROR: No se encuentra apikey.py" -ForegroundColor Red
    Write-Host "Por favor, crea el archivo con tu API key de Groq" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "ESPECIALIZACIONES DISPONIBLES:" -ForegroundColor Magenta
Write-Host "1. Quiz de Medicina - Genera quizzes con 5 opciones multiples" -ForegroundColor White
Write-Host "2. Tutor de Programación C++/Python - Crea preguntas técnicas" -ForegroundColor White  
Write-Host "3. Profesor de Idiomas Extranjeros - Enseña gramática" -ForegroundColor White
Write-Host ""
Write-Host "EJEMPLOS PARA PROBAR:" -ForegroundColor Yellow
Write-Host "- Medicina: 'Diabetes tipo 2', 'Hipertension arterial'" -ForegroundColor Gray
Write-Host "- Programación: '¿Qué es un puntero en C++?', 'Listas vs tuplas Python'" -ForegroundColor Gray
Write-Host "- Idiomas: 'Subjuntivo en francés', 'Verbos alemanes'" -ForegroundColor Gray
Write-Host ""

# Ejecutar aplicación
Write-Host "Ejecutando aplicación especializada..." -ForegroundColor Green
Write-Host "La aplicación se abrirá en: http://localhost:8501" -ForegroundColor Cyan
streamlit run app.py