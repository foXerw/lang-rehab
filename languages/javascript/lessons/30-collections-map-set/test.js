const assert = require("assert");
const { unique } = require("./exercise.js");
try {
    assert.deepStrictEqual(unique([1,2,2,3,1]), [1,2,3]);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }