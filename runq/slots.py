"""A fixed number of run slots."""


class SlotPool:
    """At most `cap` runs hold a slot at once."""

    def __init__(self, cap: int) -> None:
        self.cap = cap
        self._held: list[str] = []

    def acquire(self, run_id: str) -> bool:
        """Take a slot for run_id. False when every slot is taken."""
        if len(self._held) >= self.cap:
            return False
        self._held.append(run_id)
        return True

    def release(self, run_id: str) -> None:
        self._held.remove(run_id)

    def held(self) -> list[str]:
        return list(self._held)
