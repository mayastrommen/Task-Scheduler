def get_finish_time(task):
    """Returns finish time as it is 3rd item in list"""
    return task[2]

def schedule_tasks(tasks):
    """Selects max number of non-overlapping tasks using greedy algo"""

    # Sorts tasks by finishing time
    sorted_tasks = sorted(tasks, key = get_finish_time)
    selected_tasks = []
    last_finish_time = 0

    # Check each task for overlapping
    for task in sorted_tasks:
        name, start, finish = task
        if start >= last_finish_time:
            selected_tasks.append(task)
            last_finish_time = finish

    # Returns the optimal list of tasks
    return selected_tasks