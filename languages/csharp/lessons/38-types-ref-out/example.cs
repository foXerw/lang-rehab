namespace _38_types_ref_out;

public static class Example
{
    public static bool TryParseInt(string s, out int result) => int.TryParse(s, out result);
}
