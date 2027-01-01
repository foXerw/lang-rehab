import { area } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(area({kind:"square",side:3}), 9);
expect(area({kind:"rect",w:2,h:5}), 10);
expect(area({kind:"rect",w:0,h:4}), 0);
console.log("PASS");
