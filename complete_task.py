def complete_task(tasks):
    try:
        number = int(input("Enter task number to complete: "))
        tasks[number - 1]["completed"] = True
        print("Task completed successfully!")
    except (ValueError, IndexError):
        print("Invalid task number.")
