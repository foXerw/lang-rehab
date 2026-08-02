namespace _24_linq_deferred;

public static class Example
{
    public static IEnumerable<int> GetEvens(List<int> nums) => nums.Where(x => x % 2 == 0);
}
