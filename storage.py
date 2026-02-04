
import os
import json

ARQUIVO_JSON = 'tarefas.json'

def carregar_tarefas():
    """Carrega a lista de tarefas do arquivo JSON."""
    if not os.path.exists(ARQUIVO_JSON):
        return []

    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as arquivo:
        return json.load(arquivo)


def salvar_tarefas(tarefas):
    """Salva a lista de tarefas no arquivo JSON."""
    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)