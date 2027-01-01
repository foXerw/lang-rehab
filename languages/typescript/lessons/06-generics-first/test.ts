import { first } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(first([0,1] as const), 0);
expect(first(["a","b"]), "a");
expect(first([]), undefined);
expect(first([false]), false);
console.log("PASS");
