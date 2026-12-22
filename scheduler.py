"""FCFS, SJF, priority and round robin. A process is (name, arrival, burst, priority)."""
from collections import deque


def run(procs, pick):
    """Non-preemptive: pick chooses from the ready list."""
    left, t, out = sorted(procs, key=lambda p: p[1]), 0, []
    while left:
        ready = [p for p in left if p[1] <= t]
        if not ready:
            t = left[0][1]
            continue
        p = pick(ready)
        left.remove(p)
        out.append((p[0], t, t + p[2]))
        t += p[2]
    return out


def fcfs(procs): return run(procs, lambda r: r[0])
def sjf(procs): return run(procs, lambda r: min(r, key=lambda p: p[2]))
def priority(procs): return run(procs, lambda r: min(r, key=lambda p: p[3]))


def round_robin(procs, quantum=2):
    waiting = deque(sorted(procs, key=lambda p: p[1]))
    ready, left, t, out = deque(), {p[0]: p[2] for p in procs}, 0, []
    while waiting or ready:
        if not ready:
            t = max(t, waiting[0][1])
        while waiting and waiting[0][1] <= t:
            ready.append(waiting.popleft()[0])
        name = ready.popleft()
        step = min(quantum, left[name])
        out.append((name, t, t + step))
        t += step
        left[name] -= step
        while waiting and waiting[0][1] <= t:
            ready.append(waiting.popleft()[0])
        if left[name]:
            ready.append(name)
    return out


def average_waiting(procs, timeline):
    finish = {name: end for name, _, end in timeline}
    return sum(finish[n] - a - b for n, a, b, _ in procs) / len(procs)


if __name__ == "__main__":
    jobs = [("P1", 0, 7, 3), ("P2", 2, 4, 1), ("P3", 4, 1, 4), ("P4", 5, 4, 2)]
    for algo in (fcfs, sjf, priority, round_robin):
        line = algo(jobs)
        print(f"{algo.__name__:12} avg wait {average_waiting(jobs, line):5.2f} | "
              + " ".join(f"{n}[{s}-{e}]" for n, s, e in line))
