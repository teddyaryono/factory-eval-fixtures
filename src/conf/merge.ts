export type Json = null | boolean | number | string | Json[] | { [key: string]: Json };

export type Config = { [key: string]: Json };

/** Merge config layers; a later layer wins. */
export function mergeConfig(...layers: Config[]): Config {
  const out: Config = {};
  for (const layer of layers) Object.assign(out, layer);
  return out;
}
