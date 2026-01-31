task =[]

def adding():
    task.append(input("what do you want to do: "))
    print("Task added!")

def removing():
    try:
        removing_task = int  (input("which number of the task do you want to remove: "))
        index = removing_task - 1
        removed = task.pop (index)
        print(f"Removed: {removed}")
    except (ValueError, IndexError):
        print("Invalid task number")


def showing_list():
    for i, t in enumerate(task, start=1):
        print(f"{i}. {t}")


running = True
while running:
    command = input("add - adds an action; remove - removes an action; list - shows all added actions: ") 
    if command == "add":
        adding()
    elif command == "remove":
        removing()
    elif command == "list":
        showing_list()
    elif command == "quit":
        print("goodbye")
        running = False