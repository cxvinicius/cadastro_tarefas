import time
from storage import carregar_tarefas
from tarefas import GerenciadorTarefas
from utils import aviso_secundario, erro, titulo, linha


def mostrar_menu():
    print(linha())
    titulo('======= MENU PRINCIPAL ======'.center(42))
    print(linha())
    print('[1] Adicionar')
    print('[2] Listar')
    print('[3] Concluir')
    print('[4] Remover')
    print('[0] Sair')
    print(linha())


def main():
    gerenciador = GerenciadorTarefas()
    dados = carregar_tarefas()
    gerenciador.carregar(dados)

    while True:
        mostrar_menu()
        op = input('Digite a sua opção: ').strip()

        if not op.isdigit():
            erro('Digite uma opção válida!')
            time.sleep(1)
            continue
        match op:
            case '1':
                aviso_secundario('Cadastrando tarefas...')
                time.sleep(0.5)
                gerenciador.adicionar()

            case '2':
                aviso_secundario('Listando tarefas...')
                time.sleep(0.5)
                gerenciador.listar()

            case '3':
                aviso_secundario('Concluindo tarefas    ...')
                time.sleep(0.5)
                gerenciador.concluir()

            case '4':
                aviso_secundario('Removendo tarefas ...')
                time.sleep(0.5)
                gerenciador.remover()

            case '0':
                aviso_secundario('Saindo do sistema...')
                print('Volte sempre!')
                break

            case _:
                erro('Opção inválida!')
                time.sleep(1)
                continue


if __name__ == "__main__":
    main()