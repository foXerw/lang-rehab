import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.parse("-7",9), -7);
        expect(Exercise.parse("+0",9), 0);
        expect(Exercise.parse(null,9), 9);
        expect(Exercise.parse(" 2",9), 9);
        expect(Exercise.parse("2147483648",-1), -1);
        System.out.println("PASS");
    }
}
