import time
from storage import carregar_tarefas, salvar_tarefas
from tarefas import adicionar_tarefas, listar_tarefas, concluir_tarefas, remover_tarefas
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
    tarefas = carregar_tarefas()
    while True:
        mostrar_menu()
        op = input('Digite a sua opção: ').strip()

        if not op.isdigit():
            erro('Erro: digite uma opção válida!')
            time.sleep(1)
            continue

        if op == '1':
            aviso_secundario('Cadastrando tarefas...')
            time.sleep(0.5)
            adicionar_tarefas(tarefas)

        elif op == '2':
            aviso_secundario('Exibindo tarefas...')
            time.sleep(0.5)
            listar_tarefas(tarefas)

        elif op == '3':
            aviso_secundario('Concluindo tarefas...')
            time.sleep(0.5)
            concluir_tarefas(tarefas)

        elif op == '4':
            aviso_secundario('Removendo tarefas...')
            time.sleep(0.5)
            remover_tarefas(tarefas)

        elif op == '0':
            aviso_secundario('Saindo do sistema...')
            print('Volte sempre!')
            break

        else:
            erro('Erro: digite uma opção válida!')
            time.sleep(1)
            continue

if __name__ == "__main__":
    main()
