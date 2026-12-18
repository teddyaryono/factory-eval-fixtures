# runq-py (eval repo)

A small run queue: runs, a store, a stale-run sweep and a fixed number of run slots.
Tests: `python -m pytest -q`.

Run statuses: `queued`, `running`, `waiting_approval`, then one of `succeeded`, `failed`, `stopped`.
A run holds a slot while it runs. It gives the slot back while it waits for approval, and
takes one again when it is approved.

- `runq/models.py`: the `Run` record and status names
- `runq/store.py`: in-memory store
- `runq/sweep.py`: fails runs whose heartbeat is too old
- `runq/slots.py`: the slot pool
- `runq/service.py`: start, wait for approval, resume, finish
