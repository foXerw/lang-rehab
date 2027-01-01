import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.rank(List.of(new Exercise.Student("B",7), new Exercise.Student("X",8), new Exercise.Student("A",7))), List.of("X","A","B"));
        expect(Exercise.rank(List.of()), List.of());
        System.out.println("PASS");
    }
}
