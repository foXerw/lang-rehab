namespace _42_modern_global_usings;

using Xunit;

[Trait("Lesson", "42-modern-global-usings")]
public class Tests
{
    [Fact]
    public void TestGetTypeName()
    {
        Assert.Equal("Int32", Exercise.GetTypeName());
    }
}
