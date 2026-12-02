from storage import load_tasks, save_tasks
from utils import get_non_empty_string, get_valid_index

def display_menu():
    print("\n--- SWYNEX Task Manager CLI ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks found. Add one to get started!")
        return
    print("\nYour Tasks:")
    for idx, task in enumerate(tasks, start=1):
        status = "[✓]" if task["completed"] else "[ ]"
        print(f"{idx}. {status} {task['title']}")

def add_task(tasks):
    title = get_non_empty_string("Enter task description: ")
    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")

def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    idx = get_valid_index("Enter the task number to mark complete: ", len(tasks))
    tasks[idx]["completed"] = True
    save_tasks(tasks)
    print("Task marked as completed!")

def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    idx = get_valid_index("Enter the task number to delete: ", len(tasks))
    removed = tasks.pop(idx)
    save_tasks(tasks)
    print(f"Deleted task: '{removed['title']}'")

def main():
    tasks = load_tasks()
    while True:
        display_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select a number from 1 to 5.")

if __name__ == "__main__":
    main()