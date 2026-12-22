# cpu-scheduling-simulator

FCFS, SJF, round robin and priority.

## Run

```bash
python scheduler.py
```

## Example output

```text
fcfs         avg wait  4.75 | P1[0-7] P2[7-11] P3[11-12] P4[12-16]
sjf          avg wait  4.00 | P1[0-7] P3[7-8] P2[8-12] P4[12-16]
priority     avg wait  5.50 | P1[0-7] P2[7-11] P4[11-15] P3[15-16]
round_robin  avg wait  5.00 | P1[0-2] P2[2-4] P1[4-6] P3[6-7] P2[7-9] P4[9-11] P1[11-13] P4[13-15] P1[15-16]
```

## Concepts practised

- CPU scheduling
- Waiting time
- Preemption

## Tests

```bash
pytest
```
