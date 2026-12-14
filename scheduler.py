def get_finish_time(task):
    return task[2]

def schedule_tasks(tasks):
    sorted_tasks = sorted(tasks, key = get_finish_time)
    selected_tasks = []
    last_finish_time = 0
    for task in sorted_tasks:
        name, start, finish = task
        if start >= last_finish_time:
            selected_tasks.append(task)
            last_finish_time = finish
    return selected_tasks