import { hasId } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(hasId({id:""}), true);
expect(hasId({id:1}), false);
expect(hasId(null), false);
expect(hasId("x"), false);
expect(hasId({}), false);
console.log("PASS");
