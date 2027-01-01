import { safe } from "./exercise";

function expect(actual: unknown, expected: unknown): void {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error("Expected " + JSON.stringify(expected) + ", got " + JSON.stringify(actual));
  }
}

async function test() {
  let calls = 0;
  expect(await safe(async () => { calls++; return 0; }, 3), 0);
  expect(calls, 1);
  expect(await safe(() => Promise.reject("x"), "offline"), "offline");
  expect(await safe(() => { throw Error(); }, 1), 1);
  console.log("PASS");
}
test();
