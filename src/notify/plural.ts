/** "1 file", "3 files", plural(2, "box", "boxes") is "2 boxes". */
export function plural(n: number, word: string, many = `${word}s`): string {
  return `${n} ${n === 1 ? word : many}`;
}
