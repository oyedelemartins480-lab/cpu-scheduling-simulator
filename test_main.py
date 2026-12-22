from scheduler import average_waiting, fcfs, round_robin, sjf

JOBS = [("P1", 0, 7, 3), ("P2", 2, 4, 1), ("P3", 4, 1, 4), ("P4", 5, 4, 2)]


def test_schedules():
    assert average_waiting(JOBS, fcfs(JOBS)) == 4.75
    assert average_waiting(JOBS, sjf(JOBS)) == 4.0
    assert round_robin(JOBS)[-1][2] == 16
