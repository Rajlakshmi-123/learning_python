todos = []


def show_menu():
    print("\n=== My Todo List ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Complete task")
    print("4. Quit")


def add_task():
    task = input("Enter task: ")
    todos.append({"task": task, "done": False})
    print("Task added!")


def view_tasks():
    if not todos:
        print("No tasks yet!")
    else:
        for i, todo in enumerate(todos, 1):
            status = "✓" if todo["done"] else "○"
            print(f"{i}. {status} {todo['task']}")


def complete_task():
    view_tasks()
    num = int(input("Which task to complete? "))
    if 1 <= num <= len(todos):
        todos[num - 1]["done"] = True
        print("Task completed!")
    else:
        print("Invalid task number!")


# Main program
while True:
    show_menu()
    choice = input("Choose option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")