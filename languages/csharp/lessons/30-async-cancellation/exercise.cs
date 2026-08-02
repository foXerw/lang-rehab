namespace _30_async_cancellation;

public static class Exercise
{
    public static async Task<bool> IsCancelled(CancellationToken token)
    {
        // TODO: await Task.Delay(10, token); return false; (catch OperationCanceledException -> return true)
        return false;
    }
}
