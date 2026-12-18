import { test } from "node:test";
import assert from "node:assert/strict";
import { decodeCursor, encodeCursor } from "./cursor.ts";
import { EventStore } from "./store.ts";

test("append numbers events", () => {
  const store = new EventStore();
  assert.equal(store.append("a", 1).seq, 1);
  assert.equal(store.append("b", 2).seq, 2);
});

test("first page", () => {
  const store = new EventStore();
  for (let i = 0; i < 5; i++) store.append("tick", i);
  const page = store.list({ limit: 2 });
  assert.deepEqual(
    page.events.map((e) => e.seq),
    [1, 2],
  );
  assert.ok(page.next);
});

test("cursor round trip", () => {
  assert.equal(decodeCursor(encodeCursor(7)), 7);
  assert.throws(() => decodeCursor("nope"));
});
