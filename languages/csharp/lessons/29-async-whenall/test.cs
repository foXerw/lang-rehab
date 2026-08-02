namespace _29_async_whenall;

using Xunit;

[Trait("Lesson", "29-async-whenall")]
public class Tests
{
    [Fact]
    public async Task TestSumTasks()
    {
        Assert.Equal(30, await Exercise.SumTasks());
    }
}
