@echo off
setlocal enableextensions
title MUEGEST - Sistema Profissional de Gestao Escolar
cd /d "%~dp0"

echo.
echo  ==============================================================
echo   MUEGEST 2.0 - Sistema Profissional de Gestao Escolar
echo   A iniciar a aplicacao. Aguarde alguns instantes...
echo  ==============================================================
echo.

rem ---------------------------------------------------------------- Python
set "PY="
where py >nul 2>&1 && set "PY=py -3"
if not defined PY (
  where python >nul 2>&1 && set "PY=python"
)

if not defined PY (
  echo  [ERRO] O Python nao foi encontrado neste computador.
  echo.
  echo  Para utilizar o MUEGEST e necessario instalar o Python 3.10 ou
  echo  superior. Descarregue em:  https://www.python.org/downloads/
  echo  Durante a instalacao, active a opcao "Add Python to PATH".
  echo.
  pause
  exit /b 1
)

rem ------------------------------------------------- ambiente virtual local
if not exist "ambiente\Scripts\python.exe" (
  echo  [Instalacao] A criar o ambiente da aplicacao...
  %PY% -m venv ambiente
  if errorlevel 1 (
    echo  [ERRO] Nao foi possivel criar o ambiente virtual.
    pause
    exit /b 1
  )
)

set "PYEXE=%CD%\ambiente\Scripts\python.exe"

rem ------------------------------------------------------------ dependencias
"%PYEXE%" -c "import django" >nul 2>&1
if errorlevel 1 (
  echo  [Instalacao] A instalar componentes necessarios ^(uma unica vez^)...
  "%PYEXE%" -m pip install --upgrade pip --quiet
  "%PYEXE%" -m pip install -r requirements.txt --quiet
  if errorlevel 1 (
    echo  [ERRO] Falha ao instalar as dependencias. Verifique a ligacao a Internet.
    pause
    exit /b 1
  )
)

rem ------------------------------------------------------------- arranque
"%PYEXE%" iniciar.py %*

echo.
echo  A aplicacao foi encerrada.
pause
endlocal
