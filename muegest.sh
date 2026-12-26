#!/usr/bin/env bash
# Lançador do MUEGEST para Linux e macOS.
set -e
cd "$(dirname "$0")"

echo
echo " =============================================================="
echo "  MUEGEST 2.0 - Sistema Profissional de Gestão Escolar"
echo " =============================================================="
echo

if ! command -v python3 >/dev/null 2>&1; then
  echo " [ERRO] O Python 3 não está instalado."
  exit 1
fi

if [ ! -x "ambiente/bin/python" ]; then
  echo " [Instalação] A criar o ambiente da aplicação..."
  python3 -m venv ambiente
fi

PYEXE="./ambiente/bin/python"

if ! "$PYEXE" -c "import django" >/dev/null 2>&1; then
  echo " [Instalação] A instalar componentes necessários..."
  "$PYEXE" -m pip install --upgrade pip --quiet
  "$PYEXE" -m pip install -r requirements.txt --quiet
fi

exec "$PYEXE" iniciar.py "$@"
