while True:
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Show Statistics") 
    print("7. Sort Tasks")
    print("8. Exit")
    choice = input("Enter your choice: ")
    if choice == '9':
        break
    if choice<1 or choice>8:
        print("Invalid choice. Please try again.")
        continue    
    if choice == '1':
        task = input("Enter the task name: ")
        duedate = input("Enter the due date (YYYY-MM-DD): ")
        priority = input("Enter the priority (High, Medium, Low): ")
        add_task(task, duedate, priority)
    elif choice == '2':
        view_tasks()    
    elif choice == '3':
        task = input("Enter the task name to complete: ")
        complete_task(task)
    elif choice == '4':
        task = input("Enter the task name to delete: ")
        delete_task(task)
    elif choice == '5':
        print("Search By 1. Task Name 2. Task Status 3. Task Priority 4. Task Due Date: ")
        method = input("Enter the search method: ")
        search_task(method)
    elif choice == '6':
        show_statistics()
    else:
        sort_tasks()

def add_task(task, duedate, priority):
    task_data = {
        "status": "[X]",
        "task": task,
        "duedate": duedate,
        "priority": priority,
    }
    with open("tasks.txt", "a") as file:
        file.write(task_data["status"] + " | " + task_data["task"] + " | " + task_data["duedate"] + " | " + task_data["priority"] + "\n")
    
def view_tasks():
    with open("tasks.txt", "r") as file:
        for line in file:
            print(line)

def complete_task(task):
    with open("tasks.txt", "w") as file:
        for line in file:
            if task in line:
                line = line.replace("[X]", "[✓]")
            file.write(line)  
            print("Task marked as completed.")          
        
def delete_task(task):
    with open("tasks.txt", "w") as file:
        for line in file:
            if task not in line:
                 file.write(line)
            print("Task deleted successfully.") 

def search_task(method):            
    if method == '1':
        task = input("Enter the task name to search: ")
    elif method == '2':    
        task = input("Enter the task status to search (Completed/Not Completed): ")
    elif method == '3': 
        task = input("Enter the task priority to search (High/Medium/Low): ")
    elif method == '4':
        task = input("Enter the task due date to search (YYYY-MM-DD): ") 
    with open("tasks.txt", "r") as file:
            for line in file:
                if task in line:
                    print(line)
                if task=="completed" and "[✓]" in line:
                    print(line)
                if task=="not completed" and "[X]" in line:
                    print(line)

                            
