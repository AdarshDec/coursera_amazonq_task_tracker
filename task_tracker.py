class Task:
    """Represents a single task with a name and priority."""

    def __init__(self, name, priority):
        """
        Args:
            name (str): The task name.
            priority (int): Priority level between 1 (highest) and 5 (lowest).
        """
        self.name = name
        self.priority = int(priority)

    def __str__(self):
        return f"[Priority {self.priority}] {self.name}"

class TaskManager:
    """Manages a collection of Task objects in memory."""

    def __init__(self):
        self.tasks = []

    def add_task(self, name, priority):
        """Add a task and re-sort the list by priority ascending."""
        task = Task(name, priority)
        self.tasks.append(task)
        self.tasks.sort(key=lambda x: x.priority)

    def list_tasks(self):
        """Print all tasks to stdout, numbered from 1."""
        if not self.tasks:
            print("No tasks found.")
        for i, task in enumerate(self.tasks):
            print(f"{i + 1}. {task}")

    def remove_task(self, index):
        """Remove a task by its 0-based index."""
        self.tasks.pop(index)

def get_int_input(prompt):
    """Prompt the user until a valid integer is entered."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_non_empty_input(prompt):
    """Prompt the user until a non-empty string is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")

def print_menu():
    print("\nTask Tracker")
    print("1. Add task")
    print("2. List tasks")
    print("3. Remove task")
    print("4. Exit")

def main():
    manager = TaskManager()
    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            name = get_non_empty_input("Enter task name: ")
            priority = get_int_input("Enter priority (1-5): ")
            while priority not in range(1, 6):
                print("Priority must be between 1 and 5.")
                priority = get_int_input("Enter priority (1-5): ")
            manager.add_task(name, priority)
            print("Task added.")

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.list_tasks()
            index = get_int_input("Enter task number to remove: ")
            while index not in range(1, len(manager.tasks) + 1):
                print(f"Please enter a number between 1 and {len(manager.tasks)}.")
                index = get_int_input("Enter task number to remove: ")
            manager.remove_task(index - 1)
            print("Task removed.")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()