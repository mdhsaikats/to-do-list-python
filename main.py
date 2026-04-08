tasks = []


def show_task():
    if len(tasks) == 0:
        print("No Task A")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def add_task():
    task = input("Enter task:")
    tasks.append(task)
    print("Task added!")


def delete_task():
    show_task()
    try:
        task_no = int(input("Enter task number to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            print(f"Delete: {removed}")
        else:
            print("Invalid task number.")
    except:
        print("Please enter a valid number.")


while True:
    print("\n==== TO-DO LIST ====")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")
    choice = input("Choose an option")
    if choice == "1":
        show_task()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        break
    else:
        print("Invalid Option")
