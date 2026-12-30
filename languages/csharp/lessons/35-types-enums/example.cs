namespace _35_types_enums;

public enum Color { Red, Green, Blue }

public static class Exercise
{
    public static string DescribeColor(Color c) => c switch { Color.Red => "red", _ => "other" };
}
