from tasks import get_tasks
from scheduler import schedule_tasks

def format_time(minutes):
    """Converts minutes into user-friendly time with AM and PM"""

    hours = minutes // 60
    mins = minutes % 60

    # Determines whether AM or PM is needed
    if hours < 12:
        period = "AM"
    else:
        period = "PM"
    display_hour = hours % 12

    # Clarifies that midnight and noon are both 12
    if display_hour == 0:
        display_hour = 12

    return f"{display_hour}:{mins:02d} {period}"

def main():
    """Run and display task scheduler"""

    print("Greedy Task Scheduler\n")
    tasks = get_tasks()

    # Checks for absence of tasks by user
    if not tasks:
        print("No tasks entered.\n")
        return

    # Runs greedy algorithm on task list
    selected_tasks = schedule_tasks(tasks)

    # Displays optimized schedule
    print("Optimal Schedule: ")
    print("--------------------")
    for task in selected_tasks:
        name, start, finish = task
        print(f"{name}: {format_time(start)} - {format_time(finish)}")
    print("Total tasks scheduled: ", len(selected_tasks))

if __name__ == "__main__":
    main()