"""The stale sweep: fail runs whose agent stopped sending heartbeats."""

from .store import RunStore

STALE_ERROR = "No heartbeat for {age:.0f} seconds"


def sweep_stale(store: RunStore, now: float, max_age: float) -> list[str]:
    """Fail runs whose last heartbeat is more than max_age seconds old. Returns the ids it failed."""
    failed = []
    for run in store.all():
        age = now - run.heartbeat
        if run.status == "running" and age > max_age:
            store.set_status(run.id, "failed", STALE_ERROR.format(age=age))
            failed.append(run.id)
    return failed
