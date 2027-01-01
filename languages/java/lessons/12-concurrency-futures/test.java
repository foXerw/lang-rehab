import java.util.concurrent.CompletableFuture;
import java.util.*;

class Test {
    static void expect(Object actual, Object expected) {
        if (!Objects.equals(actual, expected)) {
            throw new AssertionError("expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) {
        expect(Exercise.sum(CompletableFuture.completedFuture(1), CompletableFuture.completedFuture(2)).join(), 3);
        var a = new CompletableFuture<Integer>();
        var b = CompletableFuture.completedFuture(-1);
        var result = Exercise.sum(a, b);
        expect(result.isDone(), false);
        a.complete(4);
        expect(result.join(), 3);
        var failed = CompletableFuture.<Integer>failedFuture(new IllegalStateException());
        expect(Exercise.sum(b, failed).isCompletedExceptionally(), true);
        System.out.println("PASS");
    }
}
