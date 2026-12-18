const UNITS: [string, number][] = [
  ["day", 86400],
  ["hour", 3600],
  ["minute", 60],
  ["second", 1],
];

/** "3 minutes ago": whole units, rounded down, the largest unit that fits. */
export function relativeTime(then: Date, now: Date): string {
  const secs = Math.floor((now.getTime() - then.getTime()) / 1000);
  for (const [unit, size] of UNITS) {
    if (secs >= size) {
      return `${Math.floor(secs / size)} ${unit}s ago`;
    }
  }
  return "0 seconds ago";
}
