const assert = require("assert");
const { evenGen } = require("./exercise.js");
try {
    assert.deepStrictEqual([...evenGen(6)], [0,2,4]);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }