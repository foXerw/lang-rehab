const assert = require("assert");
const { evens } = require("./exercise.js");
try {
    assert.deepStrictEqual(evens([1,2,3,4,5,6]), [2,4,6]);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }