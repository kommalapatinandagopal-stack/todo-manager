def delete_task(tasks):
    try:
        number = int(input("Enter task number to delete: "))
        tasks.pop(number - 1)
        print("Task deleted successfully!")
    except (ValueError, IndexError):
        print("Invalid task number.")
