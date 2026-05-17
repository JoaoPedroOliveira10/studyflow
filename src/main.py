import json
import os
import requests

FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def show_progress(tasks):
    if not tasks:
        print("Nenhuma tarefa ainda.")
        return

    done = sum(1 for t in tasks if t["done"])
    total = len(tasks)

    percent = (done / total) * 100

    print(f"\n📊 Progresso: {done}/{total} tarefas concluídas ({percent:.0f}%)\n")


def get_study_tip():
    url = "https://api.adviceslip.com/advice"

    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()

        return dados["slip"]["advice"]

    return "Não foi possível obter uma dica agora."


def add_task(tasks):
    task = input("Digite a tarefa: ")

    if task.strip() == "":
        print("❌ Tarefa inválida!")
        return

    tasks.append({
        "task": task,
        "done": False
    })

    save_tasks(tasks)

    print("✅ Tarefa adicionada!")


def list_tasks(tasks):
    print("\n📋 LISTA DE TAREFAS\n")

    if not tasks:
        print("Nenhuma tarefa.")
        return

    for i, t in enumerate(tasks):
        status = "✔" if t["done"] else "❌"

        print(f"{i} - {t['task']} [{status}]")

    show_progress(tasks)


def complete_task(tasks):
    list_tasks(tasks)

    try:
        i = int(input("Número da tarefa: "))

        tasks[i]["done"] = True

        save_tasks(tasks)

        print("✔ Tarefa concluída!")

    except (ValueError, IndexError):
        print("❌ Erro ao concluir tarefa!")


def delete_task(tasks):
    list_tasks(tasks)

    try:
        i = int(input("Número da tarefa: "))

        confirm = input("Tem certeza que deseja remover? (s/n): ")

        if confirm.lower() == "s":
            tasks.pop(i)

            save_tasks(tasks)

            print("🗑️ Tarefa removida!")

        else:
            print("❌ Operação cancelada.")

    except (ValueError, IndexError):
        print("❌ Erro ao remover tarefa!")


def main():
    tasks = load_tasks()

    while True:
        print("\n=== 📚 StudyFlow CLI ===")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Concluir tarefa")
        print("4. Remover tarefa")
        print("5. Receber dica de estudo")
        print("6. Sair")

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
            dica = get_study_tip()

            print(f"\n💡 Dica do dia:\n{dica}")

        elif op == "6":
            save_tasks(tasks)

            print("💾 Dados salvos. Até mais!")

            break

        else:
            print("❌ Opção inválida!")


if __name__ == "__main__":
    main()