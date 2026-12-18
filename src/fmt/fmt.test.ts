import { test } from "node:test";
import assert from "node:assert/strict";
import { relativeTime } from "./relative.ts";
import { setBy } from "./who.ts";

const NOW = new Date("2026-12-18T12:00:00Z");
const ago = (secs: number) => new Date(NOW.getTime() - secs * 1000);

test("setBy", () => {
  assert.equal(setBy({ id: "u1", name: "Ada" }, new Date("2026-12-16T15:50:30Z")), "Set 2026-12-16 15:50 by Ada.");
});

test("relativeTime", () => {
  assert.equal(relativeTime(ago(180), NOW), "3 minutes ago");
  assert.equal(relativeTime(ago(7200), NOW), "2 hours ago");
});
