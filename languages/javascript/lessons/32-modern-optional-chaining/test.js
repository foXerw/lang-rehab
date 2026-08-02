const assert = require("assert");
const { safeGet } = require("./exercise.js");
try {
    assert.strictEqual(safeGet({a:{b:1}}, "a.b"), 1);
    assert.strictEqual(safeGet({a:null}, "a.b"), undefined);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }