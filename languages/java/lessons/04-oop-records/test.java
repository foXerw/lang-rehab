import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.subtotal(new Exercise.Line(120, 3)), 360L);
        expect(Exercise.subtotal(new Exercise.Line(1, 0)), 0L);
        expect(Exercise.subtotal(new Exercise.Line(50000, 50000)), 2500000000L);
        System.out.println("PASS");
    }
}
