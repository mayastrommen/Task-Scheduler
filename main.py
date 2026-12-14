from tasks import get_tasks
from scheduler import schedule_tasks

def format_time(minutes):
    hours = minutes // 60
    mins = minutes % 60
    if hours < 12:
        period = "AM"
    else:
        period = "PM"
    display_hour = hours % 12
    if display_hour == 0:
        display_hour = 12
    return f"{display_hour}:{mins:02d} {period}"

def main():
    print("Greedy Task Scheduler\n")
    tasks = get_tasks()
    if not tasks:
        print("No tasks entered.\n")
        return
    selected_tasks = schedule_tasks(tasks)
    print("Optimal Schedule: \n")
    print("--------------------")
    for task in selected_tasks:
        name, start, finish = task
        print(f"{name}: {format_time(start)} - {format_time(finish)}")
    print("Total tasks scheduled: ", len(selected_tasks))
if __name__ == "__main__":
    main()