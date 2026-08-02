function memoize(fn) {
    const cache = {};
    return n => (n in cache ? cache[n] : (cache[n] = fn(n)));
}
module.exports = { memoize };