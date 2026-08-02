const assert = require("assert");
const { delay } = require("./exercise.js");
(async () => {
    try {
        const start = Date.now();
        await delay(10);
        assert.ok(Date.now() - start >= 8);
        console.log("PASS");
    } catch (e) { console.log("FAIL: " + e.message); process.exit(1); }
})();