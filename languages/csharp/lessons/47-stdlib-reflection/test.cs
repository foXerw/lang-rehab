namespace _47_stdlib_reflection;

using Xunit;

[Trait("Lesson", "47-stdlib-reflection")]
public class Tests
{
    [Fact]
    public void TestGetClassName()
    {
        Assert.Equal("Int32", Exercise.GetClassName<int>());
        Assert.Equal("String", Exercise.GetClassName<string>());
    }
}
