Sistema de Cadastro de Tarefas (Python)

Projeto em Python para gerenciar tarefas via terminal, desenvolvido com foco em modularização, boas práticas de programação e experiência do usuário.

Funcionalidades

Adicionar tarefas: solicita descrição ao usuário, valida entrada e confirma antes de salvar.

Listar tarefas: exibe tarefas com índice, nome e status (pendente/concluída).

Concluir tarefas: permite marcar tarefas como concluídas de forma interativa.

Remover tarefas: solicita confirmação antes de excluir qualquer tarefa.

Mensagens coloridas: feedback visual no terminal para sucesso, aviso e erros.

Persistência de dados: tarefas armazenadas em arquivo JSON, mantendo os registros entre execuções.

Validação de entradas: impede cadastro vazio ou ações inválidas pelo usuário.

Tecnologias utilizadas

Python 3

Terminal / Console

Manipulação de arquivos JSON

Estrutura do projeto

main.py – controla o fluxo principal do programa e interações com o usuário.

tarefas.py – funções de gerenciamento de tarefas (adicionar, listar, concluir, remover).

storage.py – funções de leitura e gravação de tarefas no arquivo JSON.

utils.py – funções utilitárias, como limpar tela, linhas e mensagens coloridas.

Objetivo do projeto

Este projeto foi desenvolvido com fins educacionais para praticar:

Modularização e organização de código.

Estruturas condicionais (if / else) e de repetição (while).

Validação de dados e tratamento de entradas inválidas.

Persistência de dados em arquivos JSON.

Boas práticas de programação, incluindo documentação e mensagens claras no terminal.

Possíveis melhorias futuras

Implementar busca de tarefas por palavra-chave.

Ordenação de tarefas por status ou data de criação.

Suporte a prioridade das tarefas.

Interface gráfica simples (Tkinter ou PySimpleGUI).