namespace _26_linq_to_objects;

using Xunit;

[Trait("Lesson", "26-linq-to-objects")]
public class Tests
{
    [Fact]
    public void TestHasNegative()
    {
        Assert.True(Exercise.HasNegative(new(){1,-2,3}));
        Assert.False(Exercise.HasNegative(new(){1,2}));
    }
}
