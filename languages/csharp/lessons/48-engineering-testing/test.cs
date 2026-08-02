namespace _48_engineering_testing;

using Xunit;

[Trait("Lesson", "48-engineering-testing")]
public class Tests
{
    [Fact]
    public void TestAdd()
    {
        Assert.Equal(5, Exercise.Add(2, 3));
        Assert.Equal(0, Exercise.Add(0, 0));
    }
}
