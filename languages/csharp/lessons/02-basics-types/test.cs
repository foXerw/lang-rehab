namespace _02_basics_types;

using Xunit;

[Trait("Lesson", "02-basics-types")]
public class Tests
{
    [Fact]
    public void TestAdd()
    {
        Assert.Equal(5, Exercise.Add(2, 3));
        Assert.Equal(0, Exercise.Add(-1, 1));
    }
}
