@echo off
echo Activando entorno virtual...
call venv\Scripts\activate.bat

echo Instalando/actualizando dependencias...
pip install -r requirements.txt

echo Ejecutando aplicacion Streamlit...
streamlit run app.py

pause