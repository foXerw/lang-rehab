import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.duration(125), "2小时5分");
        expect(Exercise.duration(0), "0小时0分");
        expect(Exercise.duration(60), "1小时0分");
        System.out.println("PASS");
    }
}
