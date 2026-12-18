"""In-memory run store. Keeps runs in the order they were added."""

from .models import Run


class RunStore:
    def __init__(self) -> None:
        self._runs: dict[str, Run] = {}

    def add(self, run: Run) -> Run:
        if run.id in self._runs:
            raise ValueError(f"run {run.id} exists")
        self._runs[run.id] = run
        return run

    def get(self, run_id: str) -> Run:
        return self._runs[run_id]

    def all(self) -> list[Run]:
        return list(self._runs.values())

    def set_status(self, run_id: str, status: str, error: str = "") -> Run:
        run = self.get(run_id)
        run.status = status
        run.error = error
        return run

    def beat(self, run_id: str, now: float) -> None:
        self.get(run_id).heartbeat = now
