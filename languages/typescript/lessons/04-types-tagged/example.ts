type Shape =
  | { kind: "square"; side: number }
  | { kind: "rect"; w: number; h: number };

export function area(shape: Shape): number {
  switch (shape.kind) {
    case "square": return shape.side ** 2;
    case "rect": return shape.w * shape.h;
  }
}
