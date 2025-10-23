# Controle de Tarefas de Desenvolvimento
# Peça ao usuário quantas tarefas ele precisa realizar hoje.
# Com um for, exiba “Tarefa X concluída” até todas estarem finalizadas.

tarefa= int(input("Digite quantas tarefas você precisa realizar hoje:"))
for i in range(1, tarefa +1):
    print(f"Tarefa {i} concluída!")