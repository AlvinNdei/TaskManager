import json #storage for our data

# tasks={''' 
# '''}# a list for the tasks
# data=json.loads(tasks)
tasks=[]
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
            print("Your current task list is as follows:")
            print(tasks)
        add()
    elif choice =="2":
        for task in tasks:
            print(task)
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
                edit()
            elif choice2=="2":
                def delete():
                    print(tasks)
                    indexx=int(input("Enter the index of the item you want to delete: ") )
                    tasks.pop(indexx)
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