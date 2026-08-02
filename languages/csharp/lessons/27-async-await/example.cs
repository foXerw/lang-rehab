namespace _27_async_await;

public static class Example
{
    public static async Task<int> DoubleAsync(int n)
    {
        await Task.Delay(1);
        return n * 2;
    }
}
