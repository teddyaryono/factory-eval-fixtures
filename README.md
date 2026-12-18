# cart-ts (eval repo)

A shopping cart in TypeScript, prices in whole cents. Tests: `node --test` (Node 24 runs the
`.ts` files directly, so imports name the `.ts` file and use `import type` for types).

- `src/cart/cart.ts`: the `Cart` (add, remove, subtotal)
- `src/cart/coupons.ts`: find and apply coupons
