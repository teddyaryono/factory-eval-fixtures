import { test } from "node:test";
import assert from "node:assert/strict";
import { mergeConfig } from "./conf/merge.ts";
import { retry } from "./retry/retry.ts";

test("retry returns the first success", async () => {
  let calls = 0;
  const value = await retry(
    async () => {
      calls++;
      if (calls < 2) throw new Error("flaky");
      return "ok";
    },
    undefined,
    async () => {},
  );
  assert.equal(value, "ok");
  assert.equal(calls, 2);
});

test("later layers win", () => {
  assert.deepEqual(mergeConfig({ a: 1, b: 2 }, { b: 3 }), { a: 1, b: 3 });
});
