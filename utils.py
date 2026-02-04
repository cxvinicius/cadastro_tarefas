import os

def linha(tam=42):
    """Retorna uma linha de separação."""
    return '-' * tam

def titulo(msg):
    """Exibe título em azul."""
    print(f'\033[34m{msg}\033[0m')

def aviso(msg):
    """Exibe aviso em amarelo."""
    print(f'\033[33m{msg}\033[0m')

def aviso_secundario(msg):
    """Exibe aviso secundário em ciano."""
    print(f'\033[36m{msg}\033[0m')

def erro(msg):
    """Exibe erro em vermelho."""
    print(f'\033[31m{msg}\033[0m')

def sucesso(msg):
    """Exibe sucesso em verde."""
    print(f'\033[32m{msg}\033[0m')
