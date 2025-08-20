#***************************** Task 1- To-Do List Application  *************************


tasks = {}  # Stores tasks 
task_id = 1

def add_task(description):
    global task_id
    tasks[task_id] = {"description": description, "completed": False}
    print(f"Task '{description}' added with ID {task_id}.")
    task_id += 1


def mark_completed(task_id):
    if task_id in tasks:
        tasks[task_id]["completed"] = True
        print(f"Task ID {task_id} marked as completed.")
    else:
        print("Invalid Task ID.")


def view_tasks():
    if not tasks:
        print("No tasks available.")
        return
    print("\nTo-Do List:")
    for tid, info in tasks.items():
        status = "✅ Completed" if info["completed"] else "❌ Not Completed"
        print(f"ID: {tid} | Task: {info['description']} | Status: {status}")


# Main Menu
while True:
    print("\n************ To-Do List Menu ****************")
    print("1. Add Task")
    print("2. Mark Task as Completed")
    print("3. View Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        desc = input("Enter task description: ")
        add_task(desc)
    elif choice == "2":
        try:
            tid = int(input("Enter Task ID to mark as completed: "))
            mark_completed(tid)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "3":
        view_tasks()
    elif choice == "4":
        print("Exiting To-Do List Application. Goodbye!!!!")
        break
    else:
        print("Invalid choice. Please try again.")