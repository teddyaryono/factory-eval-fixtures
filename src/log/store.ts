import { decodeCursor, encodeCursor } from "./cursor.ts";

export interface LogEvent {
  seq: number;
  type: string;
  data: unknown;
}

export interface Page {
  events: LogEvent[];
  /** Pass as `after` to get the next page. */
  next?: string;
}

export interface ListOptions {
  after?: string;
  limit?: number;
}

export class EventStore {
  #events: LogEvent[] = [];

  /** Stores an event. Seq numbers go 1, 2, 3, ... */
  append(type: string, data: unknown): LogEvent {
    const event = { seq: this.#events.length + 1, type, data };
    this.#events.push(event);
    return event;
  }

  /** One page of events in seq order, starting after the cursor. */
  list(opts: ListOptions = {}): Page {
    const limit = opts.limit ?? 50;
    const after = opts.after ? decodeCursor(opts.after) : 0;
    const events = this.#events.filter((e) => e.seq >= after).slice(0, limit);
    const last = events[events.length - 1];
    return { events, next: last ? encodeCursor(last.seq) : undefined };
  }
}
