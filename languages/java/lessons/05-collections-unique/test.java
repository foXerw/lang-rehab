import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.unique(List.of("z","a","z","A")), List.of("z","a","A"));
        expect(Exercise.unique(List.of()), List.of());
        System.out.println("PASS");
    }
}
