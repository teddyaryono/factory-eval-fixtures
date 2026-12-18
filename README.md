# sched-ts (eval repo)

Schedule rules and their next run time (UTC), in TypeScript. Tests: `node --test` (Node 24 runs
the `.ts` files directly, so imports name the `.ts` file and use `import type` for types).

- `src/sched/rule.ts`: `parseRule` for "every 15m", "every 2h", "daily 03:00"
- `src/sched/next.ts`: `nextRun(rule, from)`, the first time after `from` that the rule fires
