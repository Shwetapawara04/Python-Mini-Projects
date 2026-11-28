tasks = []

print("Welcome to To-Do List!")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        print("\nYour Tasks:")

        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(i, ".", task)

            number = int(input("Enter task number to remove: "))

            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                print("Task removed successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
