"""Lançador do MUEGEST para uso local (Windows, macOS e Linux).

Este script prepara a base de dados, garante a existência de contas de acesso e
arranca o servidor local, abrindo automaticamente o navegador na aplicação.

Uso:
    python iniciar.py               arranque normal
    python iniciar.py --porta 9000  usar outra porta
    python iniciar.py --sem-browser não abrir o navegador
    python iniciar.py --demo        instalar dados de demonstração
"""
from __future__ import annotations

import argparse
import os
import socket
import sys
import threading
import time
import webbrowser

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RAIZ)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "muegest.settings")

BANNER = r"""
  __  __ _   _ ___ ___ ___ ___ _____
 |  \/  | | | | __/ __| __/ __|_   _|    Sistema Profissional
 | |\/| | |_| | _| (_ | _|\__ \ | |      de Gestao Escolar
 |_|  |_|\___/|___\___|___|___/ |_|      Versao 2.0.0
"""


def porta_livre(porta: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(("127.0.0.1", porta))
            return True
        except OSError:
            return False


def procurar_porta(inicial: int) -> int:
    for porta in range(inicial, inicial + 40):
        if porta_livre(porta):
            return porta
    return inicial


def preparar(com_demo: bool) -> None:
    from django.core.management import call_command

    print("[1/3] A preparar a base de dados...")
    call_command("migrate", interactive=False, verbosity=0)

    from django.contrib.auth.models import User

    from escola.models import Configuracao, Perfil

    Configuracao.obter()

    email_dono = "mateuseduardommmmm@gmail.com"
    if not User.objects.filter(username=email_dono).exists():
        print("[2/3] A criar a conta do proprietário do software...")
        dono = User.objects.create_user(
            username=email_dono, email=email_dono, password="Deolinda25#",
            first_name="Proprietário", last_name="MUEGEST",
        )
        Perfil.objects.update_or_create(
            utilizador=dono, defaults={"papel": Perfil.PROPRIETARIO}
        )

    if not User.objects.filter(username="admin").exists():
        print("[2/3] A criar a conta de administrador (admin / admin123)...")
        utilizador = User.objects.create_superuser(
            "admin", "admin@muegest.local", "admin123",
            first_name="Administrador", last_name="do Sistema",
        )
        Perfil.objects.update_or_create(
            utilizador=utilizador, defaults={"papel": Perfil.ADMIN}
        )
    else:
        print("[2/3] Contas de acesso verificadas.")

    from escola.models import Estudante

    if com_demo or not Estudante.objects.exists():
        if com_demo:
            print("[3/3] A instalar dados de demonstracao...")
            call_command("dados_demo", "--reiniciar", verbosity=0)
        else:
            print("[3/3] Base de dados vazia: a instalar dados de exemplo...")
            call_command("dados_demo", verbosity=0)
    else:
        print("[3/3] Dados existentes preservados.")


def abrir_navegador(url: str) -> None:
    def tarefa() -> None:
        time.sleep(2.0)
        try:
            webbrowser.open(url)
        except Exception:
            pass

    threading.Thread(target=tarefa, daemon=True).start()


def main() -> int:
    analisador = argparse.ArgumentParser(description="Lancador do MUEGEST")
    analisador.add_argument("--porta", type=int, default=8765)
    analisador.add_argument("--sem-browser", action="store_true")
    analisador.add_argument("--demo", action="store_true")
    argumentos = analisador.parse_args()

    print(BANNER)

    import django

    django.setup()

    preparar(argumentos.demo)

    porta = procurar_porta(argumentos.porta)
    url = f"http://127.0.0.1:{porta}/"

    print("")
    print("=" * 62)
    print(f"  MUEGEST em funcionamento:  {url}")
    print("  Acesso: utilize uma conta institucional registada pelo administrador.")
    print("  Para encerrar, feche esta janela ou prima Ctrl+C.")
    print("=" * 62)
    print("")

    if not argumentos.sem_browser:
        abrir_navegador(url)

    from django.core.management import call_command

    try:
        call_command(
            "runserver", f"127.0.0.1:{porta}",
            use_reloader=False, verbosity=1,
        )
    except KeyboardInterrupt:
        print("\nMUEGEST encerrado. Ate breve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
