import { text } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(text(" 00 "), "00");
expect(text(0), "0");
expect(text(-2), "-2");
expect(text(" "), "");
console.log("PASS");
