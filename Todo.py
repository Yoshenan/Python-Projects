import json

file_name = "todo_list.json"

def load_tasks():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"tasks": []}

def save_tasks(tasks):
    try:
        with open(file_name, "w") as file:
            json.dump(tasks, file, indent=4)
    except:
        print("Failed to save tasks")

def view_tasks(tasks):
    task_list = tasks["tasks"]
    if len(task_list) == 0:
        print("No tasks here.")
    else:
        print("\nYour To-Do List:")
        for idx, task in enumerate(task_list):
            status = "[Completed]" if task["Complete"] else "[Pending]"
            print(f"{idx + 1}. {task['description']} | {status}")

def create_task(tasks):
    desc = input("Enter task: ").strip()
    if desc:
        tasks["tasks"].append({"description": desc, "Complete": False})
        save_tasks(tasks)
        print("Task added!")
    else:
        print("Description cannot be empty.")

def mark_task_complete(tasks):
    view_tasks(tasks)
    task_number = input("Enter task number: ").strip()

    if not task_number.isdigit():
        print("Invalid input.")
        return

    task_number = int(task_number)

    if 1 <= task_number <= len(tasks["tasks"]):
        tasks["tasks"][task_number - 1]["Complete"] = True
        save_tasks(tasks)
        print("Task marked as complete!")
    else:
        print("Invalid task number.")

def delete_tasks(tasks):
   view_tasks(tasks)

   comp_number= int(input("Enter task to delete :"))
   if 1<= comp_number <=len(tasks["tasks"]):
       if  tasks["tasks"][comp_number -1 ]["Complete"]:
        del tasks["tasks"][comp_number - 1 ]
        save_tasks(tasks)
        print("deleted task")
       else:
        print("Task didnt complete")
   else:
       print("invalid tasks")
    

       
def main():
    tasks = load_tasks()

    while True:
        print("\nTo-Do List Manager")
        print("1. View Tasks")
        print("2. Create Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            create_task(tasks)
        elif choice == "3":
            mark_task_complete(tasks)
        elif choice == "4":
            delete_tasks(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
