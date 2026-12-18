# util-ts (eval repo)

Small helpers in TypeScript. Tests: `node --test` (Node 24 runs the `.ts` files directly, so
imports name the `.ts` file and use `import type` for types).

- `src/retry/policy.ts`, `src/retry/retry.ts`: call a function again after a failure, with backoff
- `src/conf/merge.ts`: merge config layers (defaults, then file, then environment)
