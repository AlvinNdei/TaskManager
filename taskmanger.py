tasks=[]# a list for the tasks
while True:
    print("\n=========Task Manager CLI==========")
    print("Choose your operation:")
    print("1. Add a task")
    print("2. Update task")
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
        def update():
            print("=====Choose your operation=====")
            print("1. Edit Task")
            print("2. Delete Task")
            choice2 = input("Enter choice: ")
            if choice2 =="1":
                print("Updating task")
            elif choice2=="2":
                print("Deleting task")
            else:
                print("Invalid choice!")
        update()
    elif choice=="3":
        print("You choose 3")
    elif choice=="4":
        print("Thank you for using Task Manager!")
        break
    else:
        print("Invalid choice!")

    