export function text(x: string | number): string {
  return typeof x === "string" ? x.trim() : String(x);
}
