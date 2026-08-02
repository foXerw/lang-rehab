const assert = require("assert");
const { makeCounter } = require("./exercise.js");
try {
    const c = makeCounter();
    assert.strictEqual(c(), 1);
    assert.strictEqual(c(), 2);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }