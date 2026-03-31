"""
Concatenador de Vídeos Criativos

Este programa concatena vídeos de 3 pastas (gancho, corpo, cta) 
e gera todas as combinações possíveis em formato MP4.

Uso:
    python main.py

Requisitos:
    - moviepy
    - customtkinter
    
Instale as dependências com:
    pip install -r requirements.txt
"""

from gui import run_app


def main():
    """Ponto de entrada principal da aplicação."""
    print("Iniciando Concatenador de Vídeos Criativos...")
    print("Feche a janela para encerrar o programa.")
    run_app()


if __name__ == "__main__":
    main()

