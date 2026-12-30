namespace _07_collections_list;

public static class Exercise
{
    public static List<int> Evens(List<int> nums) => nums.Where(x => x % 2 == 0).ToList();
}
