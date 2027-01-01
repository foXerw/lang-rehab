import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.name("  Ada Li "), "Ada Li");
        expect(Exercise.name(null), "guest");
        expect(Exercise.name("\t "), "guest");
        expect(Exercise.name(""), "guest");
        System.out.println("PASS");
    }
}
