print("\n=========Task Manager CLI==========")
print("Choose your operation:")
print("1. Add a task")
print("2. Update task")
print("3. Manage task")
print("4. Exit")
choice=input("Enter your choice: ")
while True:
    if choice == "1":
       print("You choose 1")
    elif choice =="2":
        print("You choose 2")
    elif choice=="3":
        print("You choose 3")
    elif choice=="4":
       print("Thank you for using Task Manager!")
       break
    else:
        print("Invalid choice!")
        #this isa comment