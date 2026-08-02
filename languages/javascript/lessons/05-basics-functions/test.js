const assert = require("assert");
const { addAll } = require("./exercise.js");
try {
    assert.strictEqual(addAll(1,2,3), 6);
    assert.strictEqual(addAll(), 0);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }