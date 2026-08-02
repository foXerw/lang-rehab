class Animal {
    constructor(name) { this.name = name; }
    speak() { return "..."; }
}
class Cat extends Animal {
    speak() {
        // TODO
        return "";
    }
}
module.exports = { Animal, Cat };