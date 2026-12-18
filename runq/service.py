"""Run life cycle on top of the store and the slot pool."""

from .slots import SlotPool
from .store import RunStore


class RunService:
    def __init__(self, store: RunStore, slots: SlotPool) -> None:
        self.store = store
        self.slots = slots

    def start(self, run_id: str) -> bool:
        """queued -> running when a slot is free. False (and still queued) when none is."""
        if self.slots.acquire(run_id):
            self.store.set_status(run_id, "running")
            return True
        return False

    def wait_for_approval(self, run_id: str) -> None:
        """The run pauses for a person; its slot goes back to the pool meanwhile."""
        self.store.set_status(run_id, "waiting_approval")
        self.slots.release(run_id)

    def resume(self, run_id: str) -> bool:
        """An approved run carries on: it needs a slot again."""
        self.store.set_status(run_id, "queued")
        return self.start(run_id)

    def finish(self, run_id: str, status: str, error: str = "") -> None:
        self.store.set_status(run_id, status, error)
        self.slots.release(run_id)
