namespace _22_generics_func_action;

using Xunit;

[Trait("Lesson", "22-generics-func-action")]
public class Tests
{
    [Fact]
    public void TestIsAllPositive()
    {
        Assert.True(Exercise.IsAllPositive(new(){1,2,3}, x => x > 0));
        Assert.False(Exercise.IsAllPositive(new(){1,-2}, x => x > 0));
    }
}
