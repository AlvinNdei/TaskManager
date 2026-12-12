import json #storage for our data
import os #for checking whether the storage file exists when we load the program

FILE_NAME="tasks.json"#json file storage

tasks=[]
if os.path.exists(FILE_NAME):
    try:
        with open(FILE_NAME,"r") as file:
            tasks=json.load(file)
    except json.JSONDecodeError:
        tasks=[]
    else:
        tasks=[]

def save_tasks():
    with open(FILE_NAME,"w") as file:
        json.dump(tasks, file, indent=4)
        
while True:
    print("\n=========Task Manager CLI==========")
    print("Choose your operation:")
    print("1. Add a task")
    print("2. View my tasks")
    print("3. Manage task")
    print("4. Exit")

    choice=input("Enter your choice: ")
    if choice == "1":
        def add():
            tasks.append(input("Input your task: "))
            save_tasks()
            print("Your current task list is as follows:")
            print(tasks)
        add()
    elif choice =="2":
        if not tasks:
            print("You have no tasks.")
        else:
            for index, task in enumerate(tasks):
                print(f"{index}: {task}")
    elif choice=="3":
        def manage():
            print("=====Choose your operation=====")
            print("1. Edit Task")
            print("2. Delete Task")
            choice2 = input("Enter choice: ")
            if choice2 =="1":
                def edit():
                    print(tasks)
                    index1=int(input("Specify index of the element you want to edit: "))
                    tasks[index1]=input("Update the task to: ")
                    save_tasks()
                    print("Task succesfully updated!")
                edit()
            elif choice2=="2":
                def delete():
                    print(tasks)
                    indexx=int(input("Enter the index of the item you want to delete: ") )
                    tasks.pop(indexx)
                    save_tasks()
                    print("Updated task list is as follows:")
                    print(tasks)
                delete()
            else:
                print("Invalid choice!")
        manage()
    elif choice=="4":
        print("Thank you for using Task Manager!")
        break
    else:
        print("Invalid choice!")   