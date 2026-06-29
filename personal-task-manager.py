from datetime import datetime


def add_task():
    task = input("Enter the task name: ")

    while True:
        duedate = input("Enter the due date (YYYY-MM-DD): ")
        try:
            datetime.strptime(duedate, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format! Try again.")

    priority = input("Enter the priority (High, Medium, Low): ")
    priority2 = priority.lower()

    while priority2 not in ["high", "medium", "low"]:
        print("Invalid priority! Try again.")
        priority = input("Enter the correct priority (High, Medium, Low): ")
        priority2 = priority.lower()

    priority = priority.title()

    task_data = {
        "status": "[X]",
        "task": task,
        "duedate": duedate,
        "priority": priority,
    }

    with open("tasks.txt", "a") as file:
        file.write(
            task_data["status"] + " | " +
            task_data["task"] + " | " +
            task_data["duedate"] + " | " +
            task_data["priority"] + "\n"
        )

    print("Task added successfully!")


def view_tasks():
    today = datetime.today().date()

    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                parts = line.strip().split(" | ")

                if len(parts) >= 4:
                    due_date = datetime.strptime(parts[2], "%Y-%m-%d").date()

                    if "[O]" in parts[0]:
                        status = "COMPLETED"
                    elif due_date < today:
                        status = "OVERDUE"
                    elif due_date == today:
                        status = "DUE TODAY"
                    else:
                        status = "UPCOMING"

                    print(line.strip(), "|", status)

    except FileNotFoundError:
        print("No tasks found.")


def complete_task(task):
    found = False

    try:
        with open("tasks.txt", "r") as file:
            lines = file.readlines()

        with open("tasks.txt", "w") as file:
            for line in lines:
                parts = line.strip().split(" | ")

                if len(parts) >= 4 and parts[1].lower() == task.lower():
                    if "[X]" in line:
                        line = line.replace("[X]", "[O]")
                    found = True
                file.write(line)

        if found:
            print("Task marked as completed.")
        else:
            print("Task not found.")

    except FileNotFoundError:
        print("No tasks found.")

def delete_task(task):
    found = False

    try:
        with open("tasks.txt", "r") as file:
            lines = file.readlines()

        with open("tasks.txt", "w") as file:
            for line in lines:
                parts = line.strip().split(" | ")

                if len(parts) >= 4 and parts[1].lower() == task.lower():
                    found = True
                else:
                    file.write(line)

        if found:
            print("Task deleted successfully.")
        else:
            print("Task not found.")

    except FileNotFoundError:
        print("No tasks found.")



def search_task(method):
    try:
        if method == '1':
            task = input("Enter the task name to search: ").lower()

        elif method == '2':
            task = input(
                "Enter the task status to search (Completed/Not Completed): "
            ).lower()

        elif method == '3':
            task = input(
                "Enter the task priority to search (High/Medium/Low): "
            ).lower()

        elif method == '4':
            task = input(
                "Enter the task due date to search (YYYY-MM-DD): "
            )

        else:
            print("Invalid search method.")
            return

        found = False

        with open("tasks.txt", "r") as file:
            for line in file:
                lower_line = line.lower()

                if method == '1':
                    parts = line.strip().split(" | ")

                    if len(parts) >= 4 and parts[1].lower() == task.lower():
                        print(line.strip())
                        found = True

                elif method == '2':
                    if task == "completed" and "[O]" in line:
                        print(line.strip())
                        found = True
                    elif task == "not completed" and "[X]" in line:
                        print(line.strip())
                        found = True

                elif method == '3':
                    parts = line.strip().split(" | ")
                    if len(parts) >= 4 and parts[3].lower() == task:
                        print(line.strip())
                        found = True

                elif method == '4':
                    parts = line.strip().split(" | ")
                    if len(parts) >= 4 and parts[2] == task:
                        print(line.strip())
                        found = True
        if not found:
            print("No matching task found.")

    except FileNotFoundError:
        print("No tasks found.")


def show_statistics():
    total_tasks = 0
    completed_tasks = 0

    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                total_tasks += 1

                if "[O]" in line:
                    completed_tasks += 1

        print("Total tasks:", total_tasks)
        print("Completed tasks:", completed_tasks)
        print("Pending tasks:", total_tasks - completed_tasks)

    except FileNotFoundError:
        print("No tasks found.")


def sort_tasks():
    print("Sort By 1. Task Name 2. Task Status 3. Task Priority 4. Task Due Date:")
    method = input("Enter the sort method: ")

    try:
        if method == '1':
            with open("tasks.txt", "r") as file:
                tasks = file.readlines()

            tasks.sort(key=lambda line: line.split(" | ")[1].lower())

            print("\nTasks Sorted by Name:\n")
            for task in tasks:
                print(task, end="")

        elif method == '2':
            print("Completed Tasks:")

            with open("tasks.txt", "r") as file:
                for line in file:
                    if "[O]" in line:
                        print(line, end="")

            print("\nPending Tasks:")

            with open("tasks.txt", "r") as file:
                for line in file:
                    if "[X]" in line:
                        print(line, end="")

        elif method == '3':
            print("High Priority Tasks:")

            with open("tasks.txt", "r") as file:
                for line in file:
                    if "High" in line:
                        print(line, end="")

            print("\nMedium Priority Tasks:")

            with open("tasks.txt", "r") as file:
                for line in file:
                    if "Medium" in line:
                        print(line, end="")

            print("\nLow Priority Tasks:")

            with open("tasks.txt", "r") as file:
                for line in file:
                    if "Low" in line:
                        print(line, end="")

        elif method == '4':
            with open("tasks.txt", "r") as file:
                tasks = file.readlines()

            tasks.sort(
                key=lambda line: datetime.strptime(
                    line.strip().split(" | ")[2],
                    "%Y-%m-%d"
                )
            )

            print("\nTasks Sorted by Due Date:\n")

            for task in tasks:
                print(task, end="")

        else:
            print("Invalid sort method.")

    except FileNotFoundError:
        print("No tasks found.")


while True:
    print("\nPersonal Task Manager")
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Show Statistics")
    print("7. Sort Tasks")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice not in ['1', '2', '3', '4', '5', '6', '7', '8']:
        print("Invalid choice. Please try again.")
        continue

    if choice == '8':
        break

    elif choice == '1':
        add_task()

    elif choice == '2':
        view_tasks()

    elif choice == '3':
        task = input("Enter the task name to complete: ")
        complete_task(task)

    elif choice == '4':
        task = input("Enter the task name to delete: ")
        delete_task(task)

    elif choice == '5':
        print("Search By 1. Task Name 2. Task Status 3. Task Priority 4. Task Due Date:")
        method = input("Enter the search method: ")
        search_task(method)

    elif choice == '6':
        show_statistics()

    elif choice == '7':
        sort_tasks()