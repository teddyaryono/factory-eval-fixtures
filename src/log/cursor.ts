/** An opaque cursor for the event with this seq. */
export function encodeCursor(seq: number): string {
  return Buffer.from(JSON.stringify({ seq })).toString("base64url");
}

export function decodeCursor(cursor: string): number {
  let value: unknown;
  try {
    value = JSON.parse(Buffer.from(cursor, "base64url").toString());
  } catch {
    throw new Error("bad cursor");
  }
  const seq = (value as { seq?: unknown } | null)?.seq;
  if (typeof seq !== "number" || !Number.isInteger(seq) || seq < 0) throw new Error("bad cursor");
  return seq;
}
