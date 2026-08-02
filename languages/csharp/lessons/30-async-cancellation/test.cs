namespace _30_async_cancellation;

using Xunit;

[Trait("Lesson", "30-async-cancellation")]
public class Tests
{
    [Fact]
    public async Task TestCancelled()
    {
        var cts = new CancellationTokenSource();
        cts.Cancel();
        Assert.True(await Exercise.IsCancelled(cts.Token));
    }
}
