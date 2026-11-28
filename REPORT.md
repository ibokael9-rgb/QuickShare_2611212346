# CPU Scheduling Simulator

### Operating Systems 1 — Practical Project

- Programming Language: Python
- Scheduling Algorithms: FCFS and Round Robin
- Round Robin Time Quantum: 4
- Group: 2EQU

## 1. Introduction

This project simulates CPU scheduling using two algorithms: First Come, First Served (FCFS) and Round Robin (RR). The program reads process data from an input file, displays the execution order using Gantt timelines, calculates scheduling metrics, and compares the results of both algorithms.

The project uses the process data assigned to group 2EQU.

## 2. Project Objectives

The objectives of this project are to:

- Implement FCFS and Round Robin scheduling algorithms.
- Read process data and the time quantum from an input file.
- Display the execution order using Gantt timelines.
- Calculate completion, turnaround, waiting, and response times.
- Compare the average results of both algorithms.

## 3. Scheduling Algorithms

### 3.1 First Come, First Served (FCFS)

FCFS is a non-preemptive scheduling algorithm. Processes are executed according to their arrival times. Once a process starts running, it continues until it finishes.

### 3.2 Round Robin (RR)

Round Robin is a preemptive scheduling algorithm. Each ready process receives up to one time quantum of CPU time. If the process is not complete when its time slice ends, it returns to the end of the ready queue.

The time quantum used in this project is q = 4.

## 4. Input Data

The input file contains six processes. Each process has a name, arrival time, burst time, and priority. Priority is included in the input format but is not used by FCFS or Round Robin.

| Process | Arrival Time | Burst Time | Priority |
| ------- | -----------: | ---------: | -------: |
| P1      |            0 |          9 |        1 |
| P2      |            1 |          2 |        2 |
| P3      |            1 |          8 |        5 |
| P4      |            1 |          6 |        5 |
| P5      |            1 |          8 |        1 |
| P6      |            4 |          4 |        1 |

## 5. Performance Metrics

The program calculates the following metrics:

- Completion Time (CT): The time when a process finishes.
- Turnaround Time (TAT): The time from a process's arrival until its completion.
- Waiting Time (WT): The time a process spends waiting for CPU service.
- Response Time (RT): The time from a process's arrival until it first runs.

The formulas used are:

TAT = CT - Arrival Time
WT = TAT - Burst Time
RT = First Start Time - Arrival Time

## 6. Implementation

The simulator is implemented in Python. It reads the process data and time quantum from input.txt, runs FCFS and Round Robin, and displays the Gantt timelines, process metrics, average values, and comparison results.

The program does not require external Python packages.

## 7. Experimental Results

The simulator was tested using the six processes listed in Section 4. The Round Robin time quantum was 4.

### 7.1 FCFS Results

Gantt Timeline:

P1 0-9 | P2 9-11 | P3 11-19 | P4 19-25 | P5 25-33 | P6 33-37

| Process | Finish Time | Turnaround Time | Waiting Time | Response Time |
| ------- | ----------: | --------------: | -----------: | ------------: |
| P1      |           9 |               9 |            0 |             0 |
| P2      |          11 |              10 |            8 |             8 |
| P3      |          19 |              18 |           10 |            10 |
| P4      |          25 |              24 |           18 |            18 |
| P5      |          33 |              32 |           24 |            24 |
| P6      |          37 |              33 |           29 |            29 |
| Average |           — |           21.00 |        14.83 |         14.83 |

### 7.2 Round Robin Results

Gantt Timeline:

P1 0-4 | P2 4-6 | P3 6-10 | P4 10-14 | P5 14-18 | P6 18-22 | P1 22-26 | P3 26-30 | P4 30-32 | P5 32-36 | P1 36-37

| Process | Finish Time | Turnaround Time | Waiting Time | Response Time |
| ------- | ----------: | --------------: | -----------: | ------------: |
| P1      |          37 |              37 |           28 |             0 |
| P2      |           6 |               5 |            3 |             3 |
| P3      |          30 |              29 |           21 |             5 |
| P4      |          32 |              31 |           25 |             9 |
| P5      |          36 |              35 |           27 |            13 |
| P6      |          22 |              18 |           14 |            14 |
| Average |           — |           25.83 |        19.67 |          7.33 |

## 8. Comparison

| Average Metric  |  FCFS | Round Robin |
| --------------- | ----: | ----------: |
| Waiting Time    | 14.83 |       19.67 |
| Turnaround Time | 21.00 |       25.83 |
| Response Time   | 14.83 |        7.33 |

For this set of processes, FCFS achieved lower average waiting and turnaround times. Round Robin achieved a lower average response time.
