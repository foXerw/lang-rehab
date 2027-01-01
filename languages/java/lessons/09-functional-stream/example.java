import java.util.*;

class Exercise {
    static List<Integer> halves(List<Integer> values) {
        return values.stream()
                .filter(n -> n > 0 && n % 2 == 0)
                .map(n -> n / 2)
                .toList();
    }
}
