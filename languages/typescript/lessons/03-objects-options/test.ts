import { retries } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(retries({retries:0}), 0);
expect(retries(), 3);
expect(retries({}), 3);
expect(retries({retries:null}), 3);
expect(retries({retries:5}), 5);
console.log("PASS");
