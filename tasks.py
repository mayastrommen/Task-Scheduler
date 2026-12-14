def convert_time(time):
    """Converts military time to minutes"""

    hours = time // 100
    minutes = time % 100

    # Checks if hour is within 24-hour day period
    if hours < 0 or hours > 23:
        raise ValueError("Invalid hour.")

    return hours * 60 + minutes

def create_tasks(task_name, start, finish):
    """Creates a task after validating user inputting information"""

    start_minutes = convert_time(start)
    finish_minutes = convert_time(finish)

    # Checks for valid position duration of task
    if finish_minutes <= start_minutes:
        raise ValueError("Finish time cannot be before or at start time.")

    return task_name, start_minutes, finish_minutes

def get_tasks():
    """Takes tasks inputted from user and returns them in a list"""

    # Creates task list
    tasks = []

    print("Enter your tasks below.\n")
    print("Enter 'done' when you are finished.\n")
    print("Times should be entered in military time(HHMM). (ex. 8:34am -> 0834) \n")

    # Loop that continues adding new task until user inout is 'done'
    while True:
        task_name = input("Task name: ")

        if task_name.lower() == "done":
            break
        try:
            start = int(input("Start: "))
            finish = int(input("Finish: "))

            # Validates and adds task to list
            task = create_tasks(task_name, start, finish)
            tasks.append(task)

            print("Task added.\n")
        except ValueError as error:
            print("Invalid input: ", error)
            print("Please try again.\n")
    return tasks
