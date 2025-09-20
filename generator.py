# generator.py
import numpy as np
import random
from schedulers import Process

def gen_workload(n=None):
    if n is None: n = random.randint(3, 20)
    arrivals = np.sort(np.random.uniform(0, 50, size=n))
    bursts = np.where(np.random.rand(n) < 0.7, np.random.exponential(5, n), np.random.exponential(15, n))
    priorities = np.random.randint(1, 6, size=n)
    return [Process(i, float(arrivals[i]), float(max(1, bursts[i])), int(priorities[i])) for i in range(n)]
