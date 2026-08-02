namespace _28_async_task;

using Xunit;

[Trait("Lesson", "28-async-task")]
public class Tests
{
    [Fact]
    public async Task TestCompute()
    {
        Assert.Equal(42, await Exercise.ComputeAsync());
    }
}
