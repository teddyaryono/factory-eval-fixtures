import type { Rule } from "./rule.ts";

/** The first time after `from` that the rule fires (UTC). */
export function nextRun(rule: Rule, from: Date): Date {
  if (rule.kind === "every") {
    const ms = rule.minutes * 60_000;
    return new Date(Math.floor(from.getTime() / ms) * ms + ms);
  }
  const next = new Date(from.getTime());
  next.setUTCHours(rule.hour, rule.minute, 0, 0);
  if (next < from) next.setUTCDate(next.getUTCDate() + 1);
  return next;
}
