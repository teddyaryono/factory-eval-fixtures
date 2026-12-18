import { test } from "node:test";
import assert from "node:assert/strict";
import { nextRun } from "./next.ts";
import { parseRule } from "./rule.ts";

const iso = (d: Date) => d.toISOString();

test("parse", () => {
  assert.deepEqual(parseRule("every 15m"), { kind: "every", minutes: 15 });
  assert.deepEqual(parseRule("Every 2h"), { kind: "every", minutes: 120 });
  assert.deepEqual(parseRule("daily 03:00"), { kind: "daily", hour: 3, minute: 0 });
  assert.throws(() => parseRule("daily 24:00"));
});

test("every", () => {
  assert.equal(iso(nextRun(parseRule("every 15m"), new Date("2026-12-18T10:07:00Z"))), "2026-12-18T10:15:00.000Z");
});

test("daily later today and tomorrow", () => {
  const rule = parseRule("daily 03:00");
  assert.equal(iso(nextRun(rule, new Date("2026-12-18T01:00:00Z"))), "2026-12-18T03:00:00.000Z");
  assert.equal(iso(nextRun(rule, new Date("2026-12-18T05:00:00Z"))), "2026-12-19T03:00:00.000Z");
});
