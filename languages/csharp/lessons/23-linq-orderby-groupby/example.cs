namespace _23_linq_orderby_groupby;

public static class Example
{
    public static List<int> SortDesc(List<int> nums) => nums.OrderByDescending(x => x).ToList();
}
