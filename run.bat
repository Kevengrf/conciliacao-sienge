@echo off
setlocal
cd /d "%~dp0"

echo --- Conciliador Sienge (Windows) ---

REM 1. Verifica se Python esta instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERRO: Python nao encontrado!
    echo Por favor instale o Python 3 e marque a opcao "Add to PATH".
    pause
    exit /b
)

REM 2. Cria venv se nao existir
if not exist "venv" (
    echo Criando ambiente virtual (primeira vez)...
    python -m venv venv
)

REM 3. Ativa venv
call venv\Scripts\activate.bat

REM 4. Instala dependencias se necessario (verifica se requirements existe)
if exist "requirements.txt" (
    echo Verificando dependencias...
    pip install -r requirements.txt >nul 2>&1
    playwright install chromium >nul 2>&1
)

REM 5. Inicia o script (Modo Interativo)
echo Iniciando robo...
python main.py

echo.
echo Processo finalizado.
pause
