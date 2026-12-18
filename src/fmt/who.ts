export interface User {
  /** Internal id (a Cognito sub). Not for people to read. */
  id: string;
  name?: string;
  email?: string;
}

/** The name to show for a user. */
export function displayName(user: User): string {
  return user.name ?? `@${user.id}`;
}

/** "Set 2026-12-16 15:50 by Ada." (UTC, to the minute). */
export function setBy(user: User, at: Date): string {
  const when = at.toISOString().slice(0, 16).replace("T", " ");
  return `Set ${when} by ${displayName(user)}.`;
}
