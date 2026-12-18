export interface Line {
  sku: string;
  priceCents: number;
  qty: number;
}

export class Cart {
  lines: Line[] = [];

  add(sku: string, priceCents: number, qty = 1): void {
    this.lines.push({ sku, priceCents, qty });
  }

  remove(sku: string, qty = 1): void {
    const line = this.lines.find((l) => l.sku === sku);
    if (!line) throw new Error(`no ${sku} in the cart`);
    line.qty -= qty;
  }

  /** How many of sku are in the cart. */
  count(sku: string): number {
    return this.lines.filter((l) => l.sku === sku).reduce((n, l) => n + l.qty, 0);
  }

  subtotal(): number {
    return this.lines.reduce((sum, l) => sum + l.priceCents * l.qty, 0);
  }
}
