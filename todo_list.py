import json
import os

# --- Configuration ---
DATA_FILE = 'todo_list.json'

def load_tasks():
    """Loads tasks from the JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            try:
                # Load the list of tasks (dictionaries)
                return json.load(f)
            except json.JSONDecodeError:
                # Handle case where file is empty or corrupted
                return []
    return []

def save_tasks(tasks):
    """Saves the current list of tasks to the JSON file."""
    with open(DATA_FILE, 'w') as f:
        # Save the list with indentation for readability
        json.dump(tasks, f, indent=4)

def display_tasks(tasks):
    """Prints the current to-do list."""
    print("\n--- Current To-Do List ---")
    if not tasks:
        print("Your list is empty! Time to add a new task.")
        print("-" * 30)
        return

    for index, task in enumerate(tasks, 1):
        # Determine the status display
        status = "[DONE]" if task['completed'] else "[TODO]"
        
        # Get the task description
        description = task['description']
        
        print(f"{index}. {status} {description}")
    print("-" * 30)

def add_task(tasks):
    """Prompts the user for a new task description and adds it."""
    description = input("Enter the new task description: ").strip()
    if description:
        # A task is a dictionary with a description and a boolean 'completed' status
        new_task = {
            'description': description,
            'completed': False
        }
        tasks.append(new_task)
        save_tasks(tasks)
        print(f"Task '{description}' added.")
    else:
        print("Task description cannot be empty.")

def update_task(tasks):
    """Allows the user to modify the description of an existing task."""
    display_tasks(tasks)
    if not tasks:
        return
        
    try:
        task_num = int(input("Enter the number of the task to update: "))
        if 1 <= task_num <= len(tasks):
            new_desc = input(f"Enter new description for task {task_num}: ").strip()
            if new_desc:
                tasks[task_num - 1]['description'] = new_desc
                save_tasks(tasks)
                print(f"Task {task_num} updated.")
            else:
                print("Update cancelled. Description cannot be empty.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def mark_complete(tasks):
    """Allows the user to mark an existing task as complete."""
    display_tasks(tasks)
    if not tasks:
        return
        
    try:
        task_num = int(input("Enter the number of the task to mark as complete: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]['completed'] = True
            save_tasks(tasks)
            print(f"Task {task_num} marked as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """Allows the user to delete an existing task."""
    display_tasks(tasks)
    if not tasks:
        return
        
    try:
        task_num = int(input("Enter the number of the task to delete: "))
        if 1 <= task_num <= len(tasks):
            # Use pop() to remove the task at the specified index
            deleted_task = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Task '{deleted_task['description']}' deleted.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """Main function to run the application loop."""
    tasks = load_tasks()

    while True:
        print("\n=== To-Do List Application ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task Description")
        print("4. Mark Task as Complete")
        print("5. Delete Task")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            update_task(tasks)
        elif choice == '4':
            mark_complete(tasks)
        elif choice == '5':
            delete_task(tasks)
        elif choice == '6':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()

