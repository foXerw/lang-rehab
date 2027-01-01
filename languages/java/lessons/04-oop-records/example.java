class Exercise {
    record Line(int cents, int units) {}

    static long subtotal(Line line) {
        return (long) line.cents() * line.units();
    }
}
