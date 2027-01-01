import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.day(1), "work");
        expect(Exercise.day(5), "work");
        expect(Exercise.day(6), "rest");
        expect(Exercise.day(7), "rest");
        expect(Exercise.day(0), "invalid");
        expect(Exercise.day(8), "invalid");
        System.out.println("PASS");
    }
}
