import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.days(java.time.LocalDate.parse("2024-02-01"), java.time.LocalDate.parse("2024-03-01")), 29L);
        expect(Exercise.days(java.time.LocalDate.parse("2024-01-01"), java.time.LocalDate.parse("2023-12-31")), -1L);
        expect(Exercise.days(java.time.LocalDate.parse("2023-02-01"), java.time.LocalDate.parse("2023-02-01")), 0L);
        System.out.println("PASS");
    }
}
