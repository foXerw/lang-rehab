namespace _25_linq_query_syntax;

public static class Example
{
    public static List<int> BigSquares(List<int> nums) => (from x in nums where x > 2 select x * x).ToList();
}
