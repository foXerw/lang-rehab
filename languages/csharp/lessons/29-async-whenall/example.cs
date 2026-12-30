namespace _29_async_whenall;

public static class Exercise
{
    public static async Task<int> SumTasks()
    {
        var results = await Task.WhenAll(Task.FromResult(10), Task.FromResult(20));
        return results.Sum();
    }
}
