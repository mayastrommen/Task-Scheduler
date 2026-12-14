def create_tasks(task_name, start, finish):
    if start < 0 or finish < 0:
        raise ValueError("Times cannot below time 0.")
    if finish <= start:
        raise ValueError("Finish time cannot be before or at start time.")
    return task, start, finish

def get_tasks():
    tasks = []

    print("Task Scheduler\n")
    print("Enter your tasks below.\n")
    print("Enter 'done' when you are finished.\n")
    print("Times should be entered in military time,"
          "to the closest 15 minute interval.\n")

    while True:
        task_name = input("Task name: ")

        if task_name.lower() == "done":
            break
        try:
            start = float(input("Start: "))
            finish = float(input("Finish: "))

            task = create_tasks(task_name, start, finish)
            tasks.append(task)

            print("Task added.\n")
        except ValueError as error:
            print("Invalid input: \n", error)
            print("Please try again.\n")
    return tasks
