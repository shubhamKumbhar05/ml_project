import pandas as pd
import numpy as np
import random
from schedulers import fcfs, sjf, priority_scheduling, round_robin

class Process:
    def __init__(self, arrival_time, burst_time, priority):
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority

    def to_dict(self):
        return {
            "arrival_time": self.arrival_time,
            "burst_time": self.burst_time,
            "priority": self.priority
        }

def generate_workload(num_processes):
    return [
        Process(
            arrival_time=random.randint(0, 10),
            burst_time=random.randint(1, 10),
            priority=random.randint(1, 5)
        )
        for _ in range(num_processes)
    ]

def label_dataset(num_samples=1000):
    dataset = []
    algorithms = {
        "FCFS": fcfs,
        "SJF": sjf,
        "PRIORITY": priority_scheduling,
        "RR": round_robin
    }

    for _ in range(num_samples):
        wl = generate_workload(random.randint(3, 10))
        best_algo = None
        best_turnaround = float("inf")

        for name, func in algorithms.items():
            metrics, _ = func([Process(p.arrival_time, p.burst_time, p.priority) for p in wl])
            avg_turnaround = np.mean(metrics.get("turnaround_time", []))

            if avg_turnaround < best_turnaround:
                best_turnaround = avg_turnaround
                best_algo = name

        dataset.append({
            "workload": [p.to_dict() for p in wl],
            "label": best_algo
        })

    df = pd.DataFrame(dataset)
    df.to_pickle("labeled_dataset.pkl")
    print("✅ Labeled dataset saved as labeled_dataset.pkl")
    return df

if __name__ == "__main__":
    label_dataset(2000)
