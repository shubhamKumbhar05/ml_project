# schedulers.py

from collections import deque
import numpy as np

class Process:
    def __init__(self, arrival_time, burst_time, priority):
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority

# ---------------------- FCFS ----------------------
def fcfs(processes):
    processes = sorted(processes, key=lambda p: p.arrival_time)
    time = 0
    turnaround_times = []
    
    for p in processes:
        if time < p.arrival_time:
            time = p.arrival_time
        time += p.burst_time
        turnaround_times.append(time - p.arrival_time)
    
    return {"turnaround_time": turnaround_times}, None

# ---------------------- SJF ----------------------
def sjf(processes):
    processes = sorted(processes, key=lambda p: (p.arrival_time, p.burst_time))
    time = 0
    completed = []
    turnaround_times = []

    while processes:
        available = [p for p in processes if p.arrival_time <= time]
        if not available:
            time = processes[0].arrival_time
            continue
        shortest = min(available, key=lambda p: p.burst_time)
        processes.remove(shortest)
        time += shortest.burst_time
        turnaround_times.append(time - shortest.arrival_time)
        completed.append(shortest)

    return {"turnaround_time": turnaround_times}, None

# ---------------------- Priority Scheduling ----------------------
def priority_scheduling(processes):
    processes = sorted(processes, key=lambda p: (p.arrival_time, p.priority))
    time = 0
    turnaround_times = []

    while processes:
        available = [p for p in processes if p.arrival_time <= time]
        if not available:
            time = processes[0].arrival_time
            continue
        highest_priority = min(available, key=lambda p: p.priority)
        processes.remove(highest_priority)
        time += highest_priority.burst_time
        turnaround_times.append(time - highest_priority.arrival_time)

    return {"turnaround_time": turnaround_times}, None

# ---------------------- Round Robin ----------------------
def round_robin(processes, quantum=2):
    processes = sorted(processes, key=lambda p: p.arrival_time)
    queue = deque()
    time = 0
    remaining_burst = [p.burst_time for p in processes]
    turnaround_times = [0] * len(processes)
    index = 0

    while queue or index < len(processes):
        while index < len(processes) and processes[index].arrival_time <= time:
            queue.append(index)
            index += 1
        
        if not queue:
            time = processes[index].arrival_time
            continue
        
        current = queue.popleft()
        execute_time = min(quantum, remaining_burst[current])
        time += execute_time
        remaining_burst[current] -= execute_time

        while index < len(processes) and processes[index].arrival_time <= time:
            queue.append(index)
            index += 1

        if remaining_burst[current] > 0:
            queue.append(current)
        else:
            turnaround_times[current] = time - processes[current].arrival_time

    return {"turnaround_time": turnaround_times}, None
