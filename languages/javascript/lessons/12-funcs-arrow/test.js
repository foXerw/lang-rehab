const assert = require("assert");
const { double } = require("./exercise.js");
try {
    assert.strictEqual(double(5), 10);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }