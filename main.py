from tasks import get_tasks
from scheduler import schedule_tasks

def main():
    print("Greedy Task Scheduler\n")
    tasks = get_tasks()
    if not tasks:
        print("No tasks entered.\n")
        return
    selected_tasks = schedule_tasks(tasks)
    print("Optimal Schedule: \n")
    for task in selected_tasks:
        name, start, finish = task
        print(f"{name}: {start} - {finish}")
    print("Total tasks scheduled: ", len(selected_tasks))
if __name__ == "__main__":
    main()