type Shape =
  | { kind: "square"; side: number }
  | { kind: "rect"; w: number; h: number };

export function area(shape: Shape): number {
  // TODO
  throw new Error("尚未实现");
}
