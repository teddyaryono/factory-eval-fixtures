import { test } from "node:test";
import assert from "node:assert/strict";
import { changedMessage } from "./message.ts";
import { plural } from "./plural.ts";

test("plural", () => {
  assert.equal(plural(1, "file"), "1 file");
  assert.equal(plural(3, "file"), "3 files");
  assert.equal(plural(2, "box", "boxes"), "2 boxes");
});

test("changedMessage", () => {
  assert.equal(changedMessage(["Ada"], 1), "Ada changed 1 file");
  assert.equal(changedMessage(["Ada", "Bo"], 2), "Ada and Bo changed 2 files");
  assert.equal(changedMessage(["Ada", "Bo", "Cy", "Di", "Ed"], 9), "Ada, Bo, Cy and 2 more changed 9 files");
  assert.equal(changedMessage([], 1), "Someone changed 1 file");
});
