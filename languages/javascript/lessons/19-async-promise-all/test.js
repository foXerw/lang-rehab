const assert = require("assert");
const { doubleAll } = require("./exercise.js");
(async () => {
    try {
        assert.deepStrictEqual(await doubleAll([1,2,3]), [2,4,6]);
        console.log("PASS");
    } catch (e) { console.log("FAIL: " + e.message); process.exit(1); }
})();