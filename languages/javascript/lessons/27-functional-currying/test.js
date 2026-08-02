const assert = require("assert");
const { curryAdd } = require("./exercise.js");
try {
    assert.strictEqual(curryAdd(5)(10), 15);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }