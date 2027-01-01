import java.util.*;

class Exercise {
    static Map<String, Integer> counts(List<String> words) {
        Map<String, Integer> result = new HashMap<>();
        for (String word : words) result.merge(word, 1, Integer::sum);
        return result;
    }
}
