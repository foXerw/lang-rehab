const assert = require("assert");
const { MathU } = require("./exercise.js");
try {
    assert.strictEqual(MathU.square(5), 25);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }