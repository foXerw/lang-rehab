const assert = require("assert");
const { defaultTo } = require("./exercise.js");
try {
    assert.strictEqual(defaultTo(null, "fb"), "fb");
    assert.strictEqual(defaultTo(0, "fb"), 0);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }