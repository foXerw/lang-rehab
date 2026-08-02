const assert = require("assert");
const { blockScoped } = require("./exercise.js");
try {
    assert.strictEqual(blockScoped(), 1);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }