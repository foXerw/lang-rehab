namespace _18_generics_methods;

using Xunit;

[Trait("Lesson", "18-generics-methods")]
public class Tests
{
    [Fact]
    public void TestMax()
    {
        Assert.Equal(5, Exercise.Max(3, 5));
        Assert.Equal("b", Exercise.Max("a", "b"));
    }
}
