import java.util.*;

class Exercise {
    record Student(String name, int score) {}

    static List<String> rank(List<Student> students) {
        return students.stream()
                .sorted(Comparator.comparingInt(Student::score).reversed()
                        .thenComparing(Student::name))
                .map(Student::name).toList();
    }
}
