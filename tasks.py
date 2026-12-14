def convert_time(time):
    hours = time // 100
    minutes = time % 100
    if hours < 0 or hours > 23:
        raise ValueError("Invalid hour.")
    return hours * 60 + minutes

def create_tasks(task_name, start, finish):
    start_minutes = convert_time(start)
    finish_minutes = convert_time(finish)
    if finish_minutes <= start_minutes:
        raise ValueError("Finish time cannot be before or at start time.")
    return task_name, start_minutes, finish_minutes

def get_tasks():
    tasks = []

    print("Task Scheduler\n")
    print("Enter your tasks below.\n")
    print("Enter 'done' when you are finished.\n")
    print("Times should be entered in military time(HHMM). (ex. 8:34am -> 0834) \n")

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
