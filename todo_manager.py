import os

def load_tasks(filename):
    tasks = []
    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                for line in file:
                    tasks.append(line.strip())
        except Exception as e:
            print(f"Error loading tasks: {e}")
    return tasks

def save_tasks(filename, tasks):
    try:
        with open(filename, "w") as file:
            for task in tasks:
                file.write(task + "\n")
    except Exception as e:
        print(f"Error saving tasks: {e}")

def display_tasks(tasks):
    print("\n--- CURRENT TO-DO LIST ---")
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def main():
    filename = "tasks.txt"
    tasks = load_tasks(filename)

    while True:
        print("\nTO-DO LIST MENU")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit and Save")
        
        choice = input("Select an option (1-4): ")

        if choice == '1':
            display_tasks(tasks)
        
        elif choice == '2':
            new_task = input("Enter the task description: ")
            if new_task.strip():
                tasks.append(new_task.strip())
                print("Task added successfully.")
            else:
                print("Task cannot be empty.")
        
        elif choice == '3':
            display_tasks(tasks)
            if tasks:
                try:
                    index = int(input("Enter the task number to remove: "))
                    if 1 <= index <= len(tasks):
                        removed = tasks.pop(index - 1)
                        print(f"Removed task: {removed}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")
        
        elif choice == '4':
            save_tasks(filename, tasks)
            print("Tasks saved. Exiting program.")
            break
        
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()