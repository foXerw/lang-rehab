const assert = require("assert");
const { makeCounter } = require("./exercise.js");
try {
    const c = makeCounter();
    assert.strictEqual(c(), 1);
    assert.strictEqual(c(), 2);
    assert.strictEqual(makeCounter()(), 1);
    assert.strictEqual(c(), 3);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }