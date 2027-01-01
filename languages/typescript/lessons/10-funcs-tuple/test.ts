import { bounds } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(bounds(-3,-1,-5), [-5,-1]);
expect(bounds(8), [8,8]);
expect(bounds(3,1,3), [1,3]);
console.log("PASS");
