import { test } from "node:test";
import assert from "node:assert/strict";
import { Cart } from "./cart.ts";
import { applyCoupon, findCoupon } from "./coupons.ts";

test("subtotal", () => {
  const cart = new Cart();
  cart.add("pen", 150, 2);
  cart.add("pad", 400);
  assert.equal(cart.subtotal(), 700);
  assert.equal(cart.count("pen"), 2);
});

test("remove one", () => {
  const cart = new Cart();
  cart.add("pen", 150, 2);
  cart.remove("pen");
  assert.equal(cart.count("pen"), 1);
  assert.throws(() => cart.remove("ink"));
});

test("coupons", () => {
  const coupons = [
    { code: "SAVE10", kind: "percent" as const, value: 10 },
    { code: "FIVE", kind: "fixed" as const, value: 500 },
  ];
  assert.equal(applyCoupon(999, findCoupon(coupons, "SAVE10")), 900);
  assert.equal(applyCoupon(2000, findCoupon(coupons, "FIVE")), 1500);
  assert.throws(() => findCoupon(coupons, "NOPE"));
});
