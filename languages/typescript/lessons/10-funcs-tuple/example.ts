export function bounds(first: number, ...rest: number[]): readonly [number, number] {
  let low = first, high = first;
  for (const n of rest) {
    low = Math.min(low, n);
    high = Math.max(high, n);
  }
  return [low, high];
}
