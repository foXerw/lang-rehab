namespace _34_errors_nullable_ref;

public static class Exercise
{
    public static int? ParseIntOrNull(string s) => int.TryParse(s, out var v) ? v : null;
}
