def task():
    tasks = []
    print("--- Welcome to Task Management App ---")

    # Add initial tasks
    total_task = int(input("How many tasks do you want to add initially? "))
    for i in range(1, total_task + 1):
        task_name = input(f"Enter task {i}: ")
        tasks.append({"task": task_name, "status": "Pending"})

    print("\nToday's tasks:")
    view_tasks(tasks)

    while True:
        print("\n--- MENU ---")
        operation = int(input(
            "Enter:\n"
            " 1 - Add Task\n"
            " 2 - Update Task\n"
            " 3 - Delete Task\n"
            " 4 - View Tasks\n"
            " 5 - Mark Task as Done\n"
            " 6 - Clear All Tasks\n"
            " 7 - Exit\n"
        ))

        if operation == 1:
            add = input("Enter new task: ")
            tasks.append({"task": add, "status": "Pending"})
            print(f"Task '{add}' has been successfully added!")

        elif operation == 2:
            updated_val = input("Enter the task you want to update: ")
            found = False
            for t in tasks:
                if t["task"] == updated_val:
                    up = input("Enter new task name: ")
                    t["task"] = up
                    print(f"Task '{updated_val}' updated to '{up}'")
                    found = True
                    break
            if not found:
                print("Task not found.")

        elif operation == 3:
            delete_val = input("Enter the task you want to delete: ")
            found = False
            for t in tasks:
                if t["task"] == delete_val:
                    tasks.remove(t)
                    print(f"Task '{delete_val}' deleted.")
                    found = True
                    break
            if not found:
                print("Task not found.")

        elif operation == 4:
            view_tasks(tasks)

        elif operation == 5:
            mark_done = input("Enter the task you finished: ")
            found = False
            for t in tasks:
                if t["task"] == mark_done:
                    t["status"] = "Done ✅"
                    print(f"Task '{mark_done}' marked as Done!")
                    found = True
                    break
            if not found:
                print("Task not found.")

        elif operation == 6:
            confirm = input("Are you sure you want to delete ALL tasks? (yes/no): ")
            if confirm.lower() == "yes":
                tasks.clear()
                print("All tasks cleared.")

        elif operation == 7:
            print("Exiting Task Management App. Goodbye! 👋")
            break

        else:
            print("Invalid choice, please try again.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, start=1):
            print(f"{i}. {t['task']} - {t['status']}")


# Run the app
task()
