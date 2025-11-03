#!/usr/bin/env python
import os
import sys

def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loja.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django não está instalado. Ative sua venv e instale as dependências."
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()