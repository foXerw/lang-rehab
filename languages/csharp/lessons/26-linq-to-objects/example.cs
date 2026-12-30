namespace _26_linq_to_objects;

public static class Exercise
{
    public static bool HasNegative(List<int> nums) => nums.Any(x => x < 0);
}
