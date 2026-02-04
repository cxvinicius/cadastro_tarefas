import time
from storage import salvar_tarefas
from utils import aviso, sucesso, linha,erro

def adicionar_tarefas(tarefas):
    """Solicita uma nova tarefa e adiciona à lista."""
    while True:
        tarefa = input('Digite a descrição da sua tarefa: ').strip()

        if not tarefa:
            aviso('Descrição da tarefa não pode estar vazia.')
            continue

        while True:
            resp = input('Tem certeza que deseja cadastrar essa tarefa? [S/N] ').strip().upper()

            if not resp:
                aviso('Digite S ou N!')
                continue

            resp = resp[0]

            if resp not in ('S', 'N'):
                aviso('Digite apenas S ou N!')
                continue

            if resp == 'S':
                dados = {
                    'nome': tarefa,
                    'status': 'pendente'
                }

                tarefas.append(dados)
                salvar_tarefas(tarefas)

                sucesso('Tarefa adicionada com sucesso!')
                time.sleep(1.5)
                return

            if resp == 'N':
                aviso('Tarefa não adicionada!')
                time.sleep(1.5)
                return


def listar_tarefas(tarefas):
    tamanho = len(tarefas)

    if tamanho == 0:
        aviso('Nenhuma tarefa cadastrada ainda!')
        return
    
    print(linha())
    print(f'Quantidade de tarefas: {len(tarefas)}')
    print(linha())

    for pos,c in enumerate(tarefas):
        print(f' {pos+1:<2} - {c["nome"]:<15} - {c["status"]:<10}')
    time.sleep(2)


def concluir_tarefas(tarefas):

    if not tarefas:
        aviso('Nenhuma tarefa cadastrada. Use a opção [1] para adicionar.')
        return

    listar_tarefas(tarefas)

    validar = input('Digite o numero da tafera que deseja marcar como concluida: ')

    if not validar.isdigit():
        erro('Erro: Digite apenas números.  ')
        return

    novo_validar = int(validar) - 1

    if novo_validar < 0 or novo_validar >= len(tarefas):
        erro('Erro: número de tarefa inválido. Verifique a lista e tente novamente.')
        return

    if tarefas[novo_validar]['status'] == 'concluida':
        aviso('Essa tarefa já está concluída!')
        return

    tarefas[novo_validar]['status'] = 'concluida'
    salvar_tarefas(tarefas)

    time.sleep(1)
    sucesso('Tarefa marcada como concluída com sucesso!')


def remover_tarefas(tarefas):

    if not tarefas:
        aviso('Nenhuma tarefa cadastrada. Use a opção [1] para adicionar.')
        return

    listar_tarefas(tarefas)

    validar = input('Digite o numero da tarefa que deseja remover: ')

    if not validar.isdigit():
        erro('Erro: Digite apenas números.  ')
        return

    novo_validar = int(validar) - 1

    if novo_validar < 0 or novo_validar >= len(tarefas):
        erro('Erro: número de tarefa inválido. Verifique a lista e tente novamente. ')
        return

    while True:
        resp = input(f'Tem certeza que deseja remover a tarefa "{tarefas[novo_validar]["nome"]}"? Essa ação não pode ser desfeita. [ S / N]  ').strip().upper()

        if not resp:
            aviso('Digite apenas S ou N!')
            continue

        resp = resp[0]

        if resp != 'S' and resp != 'N':
            aviso('Digite apenas S ou N!')
            continue

        if resp == 'S':
            time.sleep(1)
            sucesso('Tarefa removida com sucesso!')
            del tarefas[novo_validar]
            salvar_tarefas(tarefas)
            break

        elif resp == 'N':
            aviso('Transação cancelada!')
            break