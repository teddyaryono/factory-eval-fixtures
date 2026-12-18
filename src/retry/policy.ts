export interface RetryPolicy {
  /** Total calls, the first one included. */
  maxAttempts: number;
  baseDelayMs: number;
  maxDelayMs: number;
}

export const DEFAULT_POLICY: RetryPolicy = { maxAttempts: 3, baseDelayMs: 100, maxDelayMs: 2000 };

/** The wait before retry number `retry` (1 is the first retry). */
export function delayFor(policy: RetryPolicy, retry: number): number {
  return policy.baseDelayMs * 2 ** retry;
}
