# demo.py
import streamlit as st
import pandas as pd
import joblib
from schedulers import fcfs, sjf, round_robin, priority_scheduling, Process
import matplotlib.pyplot as plt

model = joblib.load("model.pkl")

st.title("ML-based CPU Scheduler Picker")

n = st.slider("Number of processes", 3, 20, 5)
processes = []
for i in range(n):
    at = st.number_input(f"Arrival time P{i}", 0.0, 50.0, float(i))
    bt = st.number_input(f"Burst time P{i}", 1.0, 50.0, 5.0)
    pr = st.number_input(f"Priority P{i}", 1, 10, 1)
    processes.append(Process(i, at, bt, pr))

if st.button("Predict Best Scheduler"):
    bursts = [p.burst for p in processes]
    arrivals = [p.arrival for p in processes]
    features = pd.DataFrame([{
        "n": len(processes),
        "mean_burst": sum(bursts)/len(bursts),
        "std_burst": pd.Series(bursts).std(),
        "mean_iat": pd.Series(arrivals).diff().mean() if len(arrivals) > 1 else 0,
        "percent_short": sum(b < 5 for b in bursts)/len(bursts),
        "load": sum(bursts)/(max(arrivals)-min(arrivals)+1e-6)
    }])
    best_alg = model.predict(features)[0]
    st.subheader(f"Best algorithm: {best_alg}")
    alg_func = {"FCFS": fcfs, "SJF": sjf, "RR": lambda p: round_robin(p, 4), "Priority": priority_scheduling}[best_alg]
    metrics, timeline = alg_func(processes)
    st.write(metrics)
