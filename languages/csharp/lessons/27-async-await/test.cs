namespace _27_async_await;

using Xunit;

[Trait("Lesson", "27-async-await")]
public class Tests
{
    [Fact]
    public async Task TestDoubleAsync()
    {
        Assert.Equal(42, await Exercise.DoubleAsync(21));
    }
}
