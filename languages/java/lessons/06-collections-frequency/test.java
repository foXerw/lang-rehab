import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.counts(List.of("go","Go","go")), Map.of("go",2,"Go",1));
        expect(Exercise.counts(List.of("")), Map.of("",1));
        expect(Exercise.counts(List.of()), Map.of());
        System.out.println("PASS");
    }
}
