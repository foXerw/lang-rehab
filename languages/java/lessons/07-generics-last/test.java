import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.last(List.of(1, 0)), Optional.of(0));
        expect(Exercise.last(List.of("x")), Optional.of("x"));
        expect(Exercise.last(Arrays.asList("x",null)), Optional.empty());
        expect(Exercise.last(List.of()), Optional.empty());
        System.out.println("PASS");
    }
}
