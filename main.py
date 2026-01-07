tarefas = []

while True:
    print("\n=== Lista de Tarefas ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Digite uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa que deseja adicionar: ")
        tarefas.append(tarefa)
        print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nTarefas:")
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i} - {tarefa}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Não há tarefas para remover.")
        else:
            print("\nTarefas:")
            for i, tarefa in enumerate(tarefas, start=1):
                print(f"{i} - {tarefa}")

            numero = int(input("Digite o número da tarefa que deseja remover: "))
            tarefas.pop(numero - 1)
            print("Tarefa removida com sucesso!")

    elif opcao == "4":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")
