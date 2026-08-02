const assert = require("assert");
const { fetchDouble } = require("./exercise.js");
(async () => {
    try {
        assert.strictEqual(await fetchDouble(21), 42);
        console.log("PASS");
    } catch (e) { console.log("FAIL: " + e.message); process.exit(1); }
})();