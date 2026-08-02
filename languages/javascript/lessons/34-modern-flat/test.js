const assert = require("assert");
const { flattenAndDouble } = require("./exercise.js");
try {
    assert.deepStrictEqual(flattenAndDouble([[1,2],[3,4]]), [2,4,6,8]);
    console.log("PASS");
} catch (e) { console.log("FAIL: " + e.message); process.exit(1); }