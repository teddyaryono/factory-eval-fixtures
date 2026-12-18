export interface Coupon {
  code: string;
  kind: "percent" | "fixed";
  /** Percent off (0 to 100) or cents off. */
  value: number;
  /** ISO time after which the coupon no longer works. */
  expiresAt?: string;
}

/** The total after the coupon, in cents. Percent discounts round down to whole cents. */
export function applyCoupon(subtotalCents: number, coupon: Coupon): number {
  if (coupon.kind === "percent") {
    return subtotalCents - Math.floor((subtotalCents * coupon.value) / 100);
  }
  return subtotalCents - coupon.value;
}

export function findCoupon(coupons: Coupon[], code: string): Coupon {
  const found = coupons.find((c) => c.code === code);
  if (!found) throw new Error(`unknown coupon ${code}`);
  return found;
}
