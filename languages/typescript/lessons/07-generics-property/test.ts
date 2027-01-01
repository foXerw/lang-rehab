import { get } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

expect(get({count:0},"count"), 0);
expect(get({name:"Joe",id:2},"name"), "Joe");
expect(get({ok:false},"ok"), false);
console.log("PASS");
