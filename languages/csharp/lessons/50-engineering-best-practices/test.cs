namespace _50_engineering_best_practices;

using Xunit;

[Trait("Lesson", "50-engineering-best-practices")]
public class Tests
{
    [Fact]
    public void TestPascalCase()
    {
        Assert.Equal("Hello", Exercise.PascalCase("hello"));
        Assert.Equal("World", Exercise.PascalCase("World"));
    }
}
