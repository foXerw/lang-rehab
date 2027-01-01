import java.util.*;

class Exercise {
    static <T> Optional<T> last(List<T> items) {
        if (items.isEmpty()) return Optional.empty();
        return Optional.ofNullable(items.get(items.size() - 1));
    }
}
