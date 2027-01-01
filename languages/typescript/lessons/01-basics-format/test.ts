import { label } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(label(12), "12ms");
expect(label(0,""), "0");
expect(label(-1,"s"), "-1s");
console.log("PASS");
