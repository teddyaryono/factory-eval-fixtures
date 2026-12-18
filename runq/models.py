"""The run record."""

from dataclasses import dataclass

ACTIVE = ("queued", "running")
FINAL = ("succeeded", "failed", "stopped")


@dataclass
class Run:
    id: str
    status: str = "queued"
    heartbeat: float = 0.0  # time (seconds) of the last heartbeat, or of creation
    error: str = ""
