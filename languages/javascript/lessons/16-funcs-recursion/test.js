const assert = require("assert");
const { factorial } = require("./exercise.js");
try {
    assert.strictEqual(factorial(5), 120);
    assert.strictEqual(factorial(0), 1);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }