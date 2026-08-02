class Dog {
    constructor(name) { this.name = name; }
    bark() { return this.name + " says Woof!"; }
}
module.exports = { Dog };