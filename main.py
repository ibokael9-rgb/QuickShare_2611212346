from dataclasses import dataclass
from collections import deque
from pathlib import Path
from typing import List, Dict, Tuple
import re

QUANTUM = 4

@dataclass
class Process:
    name: str
    arrival: int
    burst: int
    priority: int
    order: int

def process_number(name: str) -> int:
    match = re.fullmatch(r"P(\d+)", name.strip(), flags=re.IGNORECASE)
    return int(match.group(1)) if match else 10**9


def load_processes(filename: str = "input.txt") -> Tuple[List[Process], int]:
    path = Path(filename)

    if not path.exists():
        raise FileNotFoundError(
            f"Could not find {filename}. Put it in the same folder as main.py."
        )

    processes = []
    names = set()
    quantum = None

    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), 1
    ):
        line = raw_line.strip()

        if not line or line.startswith("#"):
            continue

        parts = line.split()

        if parts[0].lower() == "q":
            if len(parts) != 2:
                raise ValueError(f"Line {line_number}: q must have one value.")

            if quantum is not None:
                raise ValueError("Duplicate quantum value.")

            try:
                quantum = int(parts[1])
            except ValueError:
                raise ValueError("Quantum must be an integer.")

            if quantum <= 0:
                raise ValueError("Quantum must be greater than zero.")

            continue

        if len(parts) != 4:
            raise ValueError(
                f"Line {line_number}: expected name arrival burst priority."
            )

        name = parts[0]

        if name in names:
            raise ValueError(f"Duplicate process name: {name}")

        try:
            arrival, burst, priority = map(int, parts[1:])
        except ValueError:
            raise ValueError("Process values must be integers.")

        if arrival < 0 or burst <= 0:
            raise ValueError("Invalid arrival or burst time.")

        names.add(name)
        processes.append(
            Process(name, arrival, burst, priority, len(processes))
        )

    if not processes:
        raise ValueError("No processes found.")

    if quantum is None:
        raise ValueError("Missing quantum line: q.")

    return processes, quantum




def calculate_metrics(processes: List[Process], segments: List[Tuple[str, int, int]]) -> Dict[str, dict]:
    first_start = {}
    completion = {}

    for name, start, end in segments:
        if name == "IDLE":
            continue
        first_start.setdefault(name, start)
        completion[name] = end

    result = {}
    for p in processes:
        finish = completion[p.name]
        turnaround = finish - p.arrival
        waiting = turnaround - p.burst
        response = first_start[p.name] - p.arrival
        result[p.name] = {
            "finish": finish,
            "turnaround": turnaround,
            "waiting": waiting,
            "response": response,
        }
    return result


def fcfs(processes: List[Process]):
    ordered = sorted(processes, key=lambda p: (p.arrival, process_number(p.name), p.order))
    time = 0
    segments = []

    for p in ordered:
        if time < p.arrival:
            segments.append(("IDLE", time, p.arrival))
            time = p.arrival
        start = time
        time += p.burst
        segments.append((p.name, start, time))

    return segments, calculate_metrics(processes, segments)


def round_robin(processes: List[Process], quantum: int = QUANTUM):
    """Round Robin. Newly arrived processes join the queue before a preempted process is re-added."""
    ordered = sorted(processes, key=lambda p: (p.arrival, process_number(p.name), p.order))
    remaining = {p.name: p.burst for p in processes}
    ready = deque()
    segments = []
    time = 0
    next_index = 0

    while next_index < len(ordered) or ready:
        if not ready:
            next_arrival = ordered[next_index].arrival
            if time < next_arrival:
                segments.append(("IDLE", time, next_arrival))
                time = next_arrival

            while next_index < len(ordered) and ordered[next_index].arrival <= time:
                ready.append(ordered[next_index])
                next_index += 1

        current = ready.popleft()
        run_time = min(quantum, remaining[current.name])
        start = time
        end = time + run_time
        segments.append((current.name, start, end))
        time = end
        remaining[current.name] -= run_time

        # Add all processes that arrived during this time slice.
        while next_index < len(ordered) and ordered[next_index].arrival <= time:
            ready.append(ordered[next_index])
            next_index += 1

        # If it still has work, place it at the end of the ready queue.
        if remaining[current.name] > 0:
            ready.append(current)

    return segments, calculate_metrics(processes, segments)


def average(metrics: Dict[str, dict], key: str) -> float:
    return sum(row[key] for row in metrics.values()) / len(metrics)


def print_gantt(segments):
    colors = {
        "P1": "\033[94m",
        "P2": "\033[92m",
        "P3": "\033[95m",
        "P4": "\033[93m",
        "P5": "\033[91m",
        "P6": "\033[96m",
        "IDLE": "\033[90m",
    }

    reset = "\033[0m"
    top, middle, bottom = [], [], []

    for name, start, end in segments:
        color = colors.get(name, "\033[97m")
        width = max(7, end - start + 3, len(f"{start}-{end}") + 2)

        top.append(color + "┌" + "─" * width + "┐" + reset)
        middle.append(
            color + "│" + name.center(width) + "│" + reset
        )
        bottom.append(
            color + "│" + f"{start}-{end}".center(width) + "│" + reset
        )

    print("".join(top))
    print("".join(middle))
    print("".join(bottom))
    print("".join(
        colors.get(name, "\033[97m") + "└" + "─" * max(
            7, end - start + 3, len(f"{start}-{end}") + 2
        ) + "┘" + reset
        for name, start, end in segments
    ))


def print_results(title, segments, metrics):
    print(f"\n=== {title} ===")
    print("Gantt:")
    print_gantt(segments)
    print(f"{'Proc':<8}{'Finish':>9}{'Turnaround':>13}{'Waiting':>11}{'Response':>11}")
    for name in sorted(metrics, key=lambda n: (process_number(n), n)):
        row = metrics[name]
        print(
            f"{name:<8}{row['finish']:>9}{row['turnaround']:>13}"
            f"{row['waiting']:>11}{row['response']:>11}"
        )
    print(
        "Average: "
        f"waiting = {average(metrics, 'waiting'):.2f}  "
        f"turnaround = {average(metrics, 'turnaround'):.2f}  "
        f"response = {average(metrics, 'response'):.2f}"
    )


def comparison(fcfs_metrics, rr_metrics):
    print("\n=== Comparison (lower average is better) ===")
    for key, label in [
        ("waiting", "Waiting"),
        ("turnaround", "Turnaround"),
        ("response", "Response"),
    ]:
        a = average(fcfs_metrics, key)
        b = average(rr_metrics, key)
        if abs(a - b) < 1e-9:
            winner = "Tie"
        else:
            winner = "FCFS is better" if a < b else "Round Robin is better"
        print(f"{label:<12}: {winner} (FCFS = {a:.2f}, RR = {b:.2f})")


def main():
    try:
        processes,quantum = load_processes("input.txt")
        print(f"Loaded processes | Round Robin quantum = {quantum}")
        print(f"{'Proc':<8}{'Arrival':>10}{'Burst':>9}{'Priority':>11}")
        for p in sorted(processes, key=lambda x: (x.arrival, process_number(x.name), x.order)):
            print(f"{p.name:<8}{p.arrival:>10}{p.burst:>9}{p.priority:>11}")

        fcfs_segments, fcfs_metrics = fcfs(processes)
        rr_segments, rr_metrics = round_robin(processes, quantum)

        print_results("FCFS", fcfs_segments, fcfs_metrics)
        print_results(f"Round Robin (q={quantum})", rr_segments, rr_metrics)
        comparison(fcfs_metrics, rr_metrics)

    except (FileNotFoundError, ValueError) as error:
        print(f"ERROR: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
    