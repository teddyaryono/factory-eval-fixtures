import { DEFAULT_POLICY, delayFor } from "./policy.ts";
import type { RetryPolicy } from "./policy.ts";

export type Sleep = (ms: number) => Promise<void>;

const realSleep: Sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

/** Calls fn until it succeeds or the attempts run out. Errors may set `retryable: false`. */
export async function retry<T>(
  fn: () => Promise<T>,
  policy: RetryPolicy = DEFAULT_POLICY,
  sleep: Sleep = realSleep,
): Promise<T> {
  let attempt = 0;
  for (;;) {
    try {
      return await fn();
    } catch (err) {
      attempt++;
      if (attempt > policy.maxAttempts) throw err;
      await sleep(delayFor(policy, attempt));
    }
  }
}
