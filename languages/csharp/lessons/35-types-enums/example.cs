namespace _35_types_enums;
public static class ExEnum
{
    public static string DescribeColor(Color c) => c switch { Color.Red => "red", _ => "other" };
}
