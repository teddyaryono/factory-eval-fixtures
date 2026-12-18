from runq.models import Run
from runq.service import RunService
from runq.slots import SlotPool
from runq.store import RunStore
from runq.sweep import sweep_stale


def make(cap=2, *ids):
    store = RunStore()
    for i in ids:
        store.add(Run(i))
    return store, RunService(store, SlotPool(cap))


def test_start_until_full():
    store, svc = make(2, "a", "b", "c")
    assert svc.start("a") and svc.start("b")
    assert not svc.start("c")
    assert store.get("c").status == "queued"


def test_finish_frees_a_slot():
    store, svc = make(1, "a", "b")
    svc.start("a")
    svc.finish("a", "succeeded")
    assert svc.start("b")


def test_sweep_fails_a_stale_running_run():
    store, svc = make(2, "a")
    svc.start("a")
    assert sweep_stale(store, now=1000, max_age=300) == ["a"]
    assert store.get("a").status == "failed"
