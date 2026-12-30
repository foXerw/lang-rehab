const assert = require("assert");
const { memoize } = require("./exercise.js");
try {
    let calls = 0;
    const m = memoize(n => { calls++; return n * 2; });
    assert.strictEqual(m(5), 10);
    assert.strictEqual(m(5), 10);
    assert.strictEqual(calls, 1);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }