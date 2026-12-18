import { joinList } from "./list.ts";
import { plural } from "./plural.ts";

/** "Ada, Bo, Cy and 2 more changed 3 files". Up to three names, then a count. */
export function changedMessage(names: string[], files: number): string {
  const who = names.length ? joinList(names, { limit: 3 }) : "Someone";
  return `${who} changed ${plural(files, "file")}`;
}
