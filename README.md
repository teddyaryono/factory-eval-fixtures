# eventlog-ts (eval repo)

An in-memory event log with cursor paging, in TypeScript. Tests: `node --test` (Node 24 runs
the `.ts` files directly, so imports name the `.ts` file and use `import type` for types).

- `src/log/store.ts`: `EventStore` (append, list pages)
- `src/log/cursor.ts`: opaque page cursors
