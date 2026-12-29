from add_task import add_task
from view_task import view_tasks
from delete_task import delete_task
from complete_task import complete_task

tasks = []

while True:
    print("\n--- TO-DO LIST MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task(tasks)
    elif choice == "2":
        view_tasks(tasks)
    elif choice == "3":
        delete_task(tasks)
    elif choice == "4":
        complete_task(tasks)
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
