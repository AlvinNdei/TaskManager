import json# to store our data
import os#to acheck whether there is an existing file in the system

FILE_NAME = "tasks.json"#creates a json file in your project folder

tasks = []

# Load previously saved tasks
if os.path.exists(FILE_NAME):
    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)
    except json.JSONDecodeError:
        tasks = []


# Function to save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)
        print("Tasks saved successfully!")
        print("File location:", os.path.abspath(FILE_NAME))

#our main program
while True:
    print("\n=========Task Manager CLI==========")
    print("Choose your operation:")
    print("1. Add a task")
    print("2. View my tasks")
    print("3. Manage task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        def add():
            task = input("Input your task: ").strip()

            if task:
                tasks.append(task)
                save_tasks()
                print("Your current task list is as follows:")
                print(tasks)
            else:
                print("Task cannot be empty!")
        add()

    elif choice == "2":

        if not tasks:
            print("You have no tasks.")
        else:
            for index, task in enumerate(tasks):
                print(f"{index}: {task}")

    elif choice == "3":

        def manage():
            if not tasks:
                print("You have no tasks to manage.")
                return

            print("=====Choose your operation=====")
            print("1. Edit Task")
            print("2. Delete Task")

            choice2 = input("Enter choice: ")

            if choice2 == "1":

                def edit():
                    print(tasks)

                    try:
                        index1 = int(input("Specify index of the element you want to edit: "))

                        if 0 <= index1 < len(tasks):
                            new_task = input("Update the task to: ").strip()

                            if new_task:
                                tasks[index1] = new_task
                                save_tasks()
                                print("Task successfully updated!")
                            else:
                                print("Task cannot be empty!")
                        else:
                            print("Invalid index!")

                    except ValueError:
                        print("Please enter a valid number.")
                edit()

            elif choice2 == "2":

                def delete():
                    print(tasks)

                    try:
                        indexx = int(input("Enter the index of the item you want to delete: "))

                        if 0 <= indexx < len(tasks):
                            tasks.pop(indexx)
                            save_tasks()

                            print("Updated task list is as follows:")
                            print(tasks)
                        else:
                            print("Invalid index!")

                    except ValueError:
                        print("Please enter a valid number.")
                delete()

            else:
                print("Invalid choice!")
        manage()

    elif choice == "4":
        print("Thank you for using Task Manager!")
        break

    else:
        print("Invalid choice!")