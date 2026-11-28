# OS1 CPU Scheduling Simulator — FCFS + Round Robin

This project uses the algorithm registered for group `2EQU`: Round Robin with quantum `q = 4`.

## Files
- `main.py`: reads input, runs FCFS and Round Robin, prints Gantt timelines, per-process metrics, averages and comparison.
- `input.txt`: the six processes shown in the group's data page.
- `REPORT_TEMPLATE.md`: report outline to complete with actual program output.

## Requirements
Python 3.9 or newer. No external packages are required.

## Run
Keep `main.py` and `input.txt` in the same folder, open a terminal there, then run:

```bash
py main.py
```

## Input format
Each non-comment line contains: `process_name arrival_time burst_time priority`

Priority is read and displayed because it is part of the supplied file format. FCFS and Round Robin do not use priority.

## Scheduling rules
- FCFS: processes are run in order of arrival; a running process completes before the next one starts.
- Round Robin: each ready process receives up to 4 time units. If it is not complete, it returns to the end of the ready queue.
- Processes arriving during a time slice are added to the ready queue before the preempted process is re-added.
- If no process is ready, the CPU is marked `IDLE` until the next arrival.
- Same-arrival ordering is by process number (P1, P2, ...).

## Metrics
- Completion/Finish Time (CT): time when the process finishes.
- Turnaround Time (TAT) = CT − AT.
- Waiting Time (WT) = TAT − BT.
- Response Time (RT) = first start time − AT.

Use the program's generated results in the report. Do not manually invent or alter results.
