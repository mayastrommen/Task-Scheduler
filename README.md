# Greedy Task Scheduler

This task scheduler is a Python-based program that creates an optimized schedule through utilization of a greedy algorithm.
Selects maximum number of non-overlapping tasks from a user-given list.

## Features

- Allows user to customize task names and times
- User can have a task at any time of the day
- Schedules as many tasks as possible, in most optimal way
- Returns a schedule that can be easily read and interpreted

## Usage
- (clone or download the repo)
- (have python3 installed)
- (open terminal in project directory)
- run: python3 main.py


Example Input:

'''
Task name: Math class
Start: 830
Finish: 1030
Task added.

Task name: English class
Start: 1050
Finish: 1145
Task added.

Task name: Writing class
Start: 1330
Finish: 1530
Task added.

Task name: Drama Club
Start: 1515
Finish: 1715
Task added.

Task name: D&D Club
Start: 1200
Finish: 1315
Task added.

Task name: Team Meeting
Start: 945
Finish: 1045
Task added.
''' 


Example Output:

'''
Optimal Schedule:
Math class: 8:30 AM - 10:30 AM
English class: 10:50 AM - 11:45 AM
D&D Club: 12:00 PM - 1:15 PM
Writing class: 1:30 PM - 3:30 PM
Total tasks scheduled:  4
'''

## How it works

**Greedy Algorithm:** Algorithm that creates a solution by choosing best option step-by-step
without revisiting choices, or looking ahead.

**Implementation:** Uses Greedy Algorithm to choose the next task added based on earliest finish time, 
allowing for maximum time utilized through the schedule.

## Limitations

- User has to enter task start and end times in military format(can be difficult if one doesn't already know)
- No way to indicate priority of a task

## Improvements

- Make it easier for users to input times

## Specifics

**Algorithm Steps:**
1. Users input task names and time
2. Sorts all tasks by finishing time (earliest finish 1st)
3. Select Task that finished earliest
4. Check for overlapping finish time with the previous task
5. Selects a task if its start time is greater than or equal to the finish time for the previously selected task
6. Continue until all tasks have been checked

**Time Complexity:** O(n log n) because sorting takes O(n log n) and iterating through list takes O(n)