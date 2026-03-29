import time
from storage import salvar_tarefas
from utils import aviso, sucesso, linha,erro

class Tarefa:
    def __init__(self, nome, status='pendente'):
        self.nome = nome
        self.status = status


    def concluir(self):
        self.status = 'concluida'


    def to_dict(self):
        return {
            'nome': self.nome,
            'status': self.status
        }
    

    @staticmethod
    def from_dict(dados):
        return Tarefa(dados['nome'], dados['status'])
    

class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []


    def carregar(self, dados):
        self.tarefas = [Tarefa.from_dict(d) for d in dados]


    def salvar(self):
        salvar_tarefas([t.to_dict() for t in self.tarefas])


    def adicionar(self):
        while True:
            nome = input('Digite a descrição da sua tarefa: ').strip()

            if not nome:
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
                    self.tarefas.append(Tarefa(nome))
                    self.salvar()
                    sucesso('Tarefa adicionada com sucesso!')
                    time.sleep(1.5)
                    return

                if resp == 'N':
                    aviso('Tarefa não adicionada!')
                    time.sleep(1.5)
                    return
            
    def listar(self):
        if not self.tarefas:
            aviso('Nenhuma tarefa cadastrada ainda!')
            return

        print(linha())
        print(f'Quantidade de tarefas: {len(self.tarefas)}')
        print(linha())

        for i, t in enumerate(self.tarefas):
            print(f' {i+1:<2} - {t.nome:<15} - {t.status:<10}')

        time.sleep(2)

    def concluir(self):
        if not self.tarefas:
            aviso('Nenhuma tarefa cadastrada.')
            return

        self.listar()

        validar = input('Digite o numero da tarefa: ')

        if not validar.isdigit():
            erro('Digite apenas números.')
            return

        i = int(validar) - 1

        if i < 0 or i >= len(self.tarefas):
            erro('Número inválido.')
            return

        if self.tarefas[i].status == 'concluida':
            aviso('Já está concluída!')
            return

        self.tarefas[i].concluir()
        self.salvar()

        sucesso('Tarefa concluída!')
        time.sleep(1)

    def remover(self):
        if not self.tarefas:
            aviso('Nenhuma tarefa cadastrada.')
            return

        self.listar()

        validar = input('Digite o numero da tarefa: ')

        if not validar.isdigit():
            erro('Digite apenas números.')
            return

        i = int(validar) - 1

        if i < 0 or i >= len(self.tarefas):
            erro('Número inválido.')
            return

        while True:
            resp = input(f'Tem certeza que deseja remover a tarefa "{self.tarefas[i].nome}"? Essa ação não pode ser desfeita. [ S / N]  ').strip().upper()

            if not resp:
                aviso('Digite S ou N!')
                continue

            resp = resp[0]

            if resp not in ('S', 'N'):
                aviso('Digite apenas S ou N!')
                continue

            if resp == 'S':
                del self.tarefas[i]
                self.salvar()
                sucesso('Tarefa removida com sucesso!')
                return
            if resp == 'N':
                aviso('Transação cancelada!')
                return

