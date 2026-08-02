namespace _22_generics_func_action;

public static class Example
{
    public static bool IsAllPositive(List<int> nums, Predicate<int> check) => nums.All(x => check(x));
}
