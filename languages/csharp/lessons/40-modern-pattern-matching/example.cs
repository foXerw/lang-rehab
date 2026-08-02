namespace _40_modern_pattern_matching;

public static class Example
{
    public static string Classify(object obj) => obj switch { int i => $"int:{i}", string s => $"str:{s}", _ => "other" };
}
