import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.halves(List.of(-2,0,6,3,2,6)), List.of(3,1,3));
        expect(Exercise.halves(List.of()), List.of());
        System.out.println("PASS");
    }
}
