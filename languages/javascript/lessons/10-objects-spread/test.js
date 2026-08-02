const assert = require("assert");
const { mergeAll } = require("./exercise.js");
try {
    assert.deepStrictEqual(mergeAll([1,2], [3,4]), [1,2,3,4]);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }