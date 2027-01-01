class Exercise {
    static String name(String raw) {
        return raw == null || raw.isBlank() ? "guest" : raw.strip();
    }
}
