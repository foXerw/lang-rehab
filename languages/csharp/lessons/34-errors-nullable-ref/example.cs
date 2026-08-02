namespace _34_errors_nullable_ref;

public static class Example
{
    public static int? ParseIntOrNull(string s) => int.TryParse(s, out var v) ? v : null;
}
