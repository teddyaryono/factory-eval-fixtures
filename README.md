# notify-ts (eval repo)

Notification text, in TypeScript. Tests: `node --test` (Node 24 runs the `.ts` files directly, so
imports name the `.ts` file and use `import type` for types).

- `src/notify/message.ts`: "Ada, Bo and 2 more changed 3 files"
- `src/notify/list.ts`: `joinList`, lists for sentences ("a, b and c")
- `src/notify/plural.ts`: "1 file", "3 files"
