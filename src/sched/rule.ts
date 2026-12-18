export type Rule = { kind: "every"; minutes: number } | { kind: "daily"; hour: number; minute: number };

/** "every 15m", "every 2h" or "daily 03:00" (UTC). Throws on anything else. */
export function parseRule(text: string): Rule {
  const t = text.trim().toLowerCase();
  let m = /^every (\d+)([mh])$/.exec(t);
  if (m) {
    const minutes = Number(m[1]) * (m[2] === "h" ? 60 : 1);
    if (minutes < 1) throw new Error(`bad rule: ${text}`);
    return { kind: "every", minutes };
  }
  m = /^daily (\d{2}):(\d{2})$/.exec(t);
  if (m) {
    const hour = Number(m[1]);
    const minute = Number(m[2]);
    if (hour > 23 || minute > 59) throw new Error(`bad rule: ${text}`);
    return { kind: "daily", hour, minute };
  }
  throw new Error(`bad rule: ${text}`);
}
