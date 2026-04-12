import json
import os


FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def add_task(tasks):
    task = input("Digite a tarefa: ")
    if task.strip() == "":
        print("Tarefa inválida!")
        return
    tasks.append({"task": task, "done": False})


def list_tasks(tasks):
    if not tasks:
        print("Nenhuma tarefa.")
        return
    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "❌"
        print(f"{i} - {t['task']} [{status}]")


def complete_task(tasks):
    list_tasks(tasks)
    try:
        i = int(input("Número da tarefa: "))
        tasks[i]["done"] = True
    except (ValueError, IndexError):
        print("Erro!")


def delete_task(tasks):
    list_tasks(tasks)
    try:
        i = int(input("Número da tarefa: "))
        tasks.pop(i)
    except (ValueError, IndexError):
        print("Erro!")


def main():
    tasks = load_tasks()

    while True:
        print("\n1. Adicionar")
        print("2. Listar")
        print("3. Concluir")
        print("4. Remover")
        print("5. Sair")

        op = input("Escolha: ")

        if op == "1":
            add_task(tasks)
        elif op == "2":
            list_tasks(tasks)
        elif op == "3":
            complete_task(tasks)
        elif op == "4":
            delete_task(tasks)
        elif op == "5":
            save_tasks(tasks)
            break
        else:
            print("Opção inválida")


if __name__ == "__main__":
    main()
