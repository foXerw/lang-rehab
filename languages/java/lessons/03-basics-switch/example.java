class Exercise {
    static String day(int n) {
        return switch (n) {
            case 1, 2, 3, 4, 5 -> "work";
            case 6, 7 -> "rest";
            default -> "invalid";
        };
    }
}
