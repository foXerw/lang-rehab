import { group } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect([...group(["bb","a","cc"], s => s.length)], [[2,["bb","cc"]],[1,["a"]]]);
expect([...group([], x => x)], []);
console.log("PASS");
