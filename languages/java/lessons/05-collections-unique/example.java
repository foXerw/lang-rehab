import java.util.*;

class Exercise {
    static List<String> unique(List<String> names) {
        return List.copyOf(new LinkedHashSet<>(names));
    }
}
