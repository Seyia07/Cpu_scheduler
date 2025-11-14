# cpu_scheduler.py

def fcfs(processes):
    processes.sort(key=lambda x: x["arrival"])
    current_time = 0
    total_waiting = 0
    total_turnaround = 0

    print("\n--- FCFS Scheduling ---")
    print("Process | Arrival | Burst | Waiting | Turnaround")

    for p in processes:
        start_time = max(current_time, p["arrival"])
        completion = start_time + p["burst"]
        turnaround = completion - p["arrival"]
        waiting = turnaround - p["burst"]

        total_waiting += waiting
        total_turnaround += turnaround
        current_time = completion

        print(f"{p['id']:>7} | {p['arrival']:>7} | {p['burst']:>5} | {waiting:>7} | {turnaround:>10}")

    n = len(processes)
    print(f"Average Waiting Time: {total_waiting/n:.2f}")
    print(f"Average Turnaround Time: {total_turnaround/n:.2f}")


def srtf(processes):
    n = len(processes)
    remaining = [p["burst"] for p in processes]
    complete = 0
    current_time = 0
    waiting = [0]*n
    turnaround = [0]*n
    print("\n--- SRTF Scheduling ---")
    print("Process | Arrival | Burst | Waiting | Turnaround")

    while complete < n:
        idx = -1
        min_rem = float('inf')
        for i in range(n):
            if processes[i]["arrival"] <= current_time and remaining[i] > 0:
                if remaining[i] < min_rem:
                    min_rem = remaining[i]
                    idx = i
        if idx == -1:
            current_time += 1
            continue
        remaining[idx] -= 1
        if remaining[idx] == 0:
            complete += 1
            finish_time = current_time + 1
            turnaround[idx] = finish_time - processes[idx]["arrival"]
            waiting[idx] = turnaround[idx] - processes[idx]["burst"]
        current_time += 1

    total_waiting = sum(waiting)
    total_turnaround = sum(turnaround)

    for i, p in enumerate(processes):
        print(f"{p['id']:>7} | {p['arrival']:>7} | {p['burst']:>5} | {waiting[i]:>7} | {turnaround[i]:>10}")

    print(f"Average Waiting Time: {total_waiting/n:.2f}")
    print(f"Average Turnaround Time: {total_turnaround/n:.2f}")


def round_robin(processes, quantum):
    n = len(processes)
    remaining = [p["burst"] for p in processes]
    waiting = [0]*n
    turnaround = [0]*n
    current_time = 0
    queue = []
    arrived = [False]*n

    print("\n--- Round Robin Scheduling ---")
    print("Process | Arrival | Burst | Waiting | Turnaround")

    while True:
        done = True
        for i in range(n):
            if remaining[i] > 0:
                done = False
                if processes[i]["arrival"] <= current_time and not arrived[i]:
                    queue.append(i)
                    arrived[i] = True
        if done:
            break
        if queue:
            idx = queue.pop(0)
            exec_time = min(quantum, remaining[idx])
            remaining[idx] -= exec_time
            current_time += exec_time
            # add newly arrived
            for i in range(n):
                if processes[i]["arrival"] <= current_time and not arrived[i]:
                    queue.append(i)
                    arrived[i] = True
            if remaining[idx] > 0:
                queue.append(idx)
            else:
                turnaround[idx] = current_time - processes[idx]["arrival"]
                waiting[idx] = turnaround[idx] - processes[idx]["burst"]
        else:
            current_time += 1

    total_waiting = sum(waiting)
    total_turnaround = sum(turnaround)

    for i, p in enumerate(processes):
        print(f"{p['id']:>7} | {p['arrival']:>7} | {p['burst']:>5} | {waiting[i]:>7} | {turnaround[i]:>10}")

    print(f"Average Waiting Time: {total_waiting/n:.2f}")
    print(f"Average Turnaround Time: {total_turnaround/n:.2f}")


def priority_scheduling(processes):
    n = len(processes)
    remaining = [p["burst"] for p in processes]
    waiting = [0]*n
    turnaround = [0]*n
    current_time = 0
    complete = 0

    print("\n--- Preemptive Priority Scheduling ---")
    print("Process | Arrival | Burst | Priority | Waiting | Turnaround")

    while complete < n:
        idx = -1
        highest = -1
        for i in range(n):
            if processes[i]["arrival"] <= current_time and remaining[i] > 0:
                if processes[i]["priority"] > highest:
                    highest = processes[i]["priority"]
                    idx = i
        if idx == -1:
            current_time += 1
            continue
        remaining[idx] -= 1
        if remaining[idx] == 0:
            complete += 1
            finish_time = current_time + 1
            turnaround[idx] = finish_time - processes[idx]["arrival"]
            waiting[idx] = turnaround[idx] - processes[idx]["burst"]
        current_time += 1

    total_waiting = sum(waiting)
    total_turnaround = sum(turnaround)

    for i, p in enumerate(processes):
        print(f"{p['id']:>7} | {p['arrival']:>7} | {p['burst']:>5} | {p['priority']:>8} | {waiting[i]:>7} | {turnaround[i]:>10}")

    print(f"Average Waiting Time: {total_waiting/n:.2f}")
    print(f"Average Turnaround Time: {total_turnaround/n:.2f}")


# Example usage with the data from your assignment
fcfs_processes = [
    {"id": "P1", "arrival": 0, "burst": 8},
    {"id": "P2", "arrival": 1, "burst": 4},
    {"id": "P3", "arrival": 2, "burst": 9},
    {"id": "P4", "arrival": 3, "burst": 5},
]

srtf_processes = [
    {"id": "P1", "arrival": 3, "burst": 1},
    {"id": "P2", "arrival": 1, "burst": 4},
    {"id": "P3", "arrival": 4, "burst": 2},
    {"id": "P4", "arrival": 0, "burst": 6},
    {"id": "P5", "arrival": 2, "burst": 3},
]

rr_processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 1, "burst": 3},
    {"id": "P3", "arrival": 2, "burst": 1},
    {"id": "P4", "arrival": 3, "burst": 2},
    {"id": "P5", "arrival": 4, "burst": 3},
]

priority_processes = [
    {"id": "P1", "arrival": 0, "burst": 4, "priority": 2},
    {"id": "P2", "arrival": 1, "burst": 3, "priority": 3},
    {"id": "P3", "arrival": 2, "burst": 1, "priority": 4},
    {"id": "P4", "arrival": 3, "burst": 5, "priority": 5},
    {"id": "P5", "arrival": 4, "burst": 2, "priority": 5},
]

# Run all
fcfs(fcfs_processes)
srtf(srtf_processes)
round_robin(rr_processes, quantum=2)
priority_scheduling(priority_processes)
