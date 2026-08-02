namespace _39_types_extension_methods;

using Xunit;

[Trait("Lesson", "39-types-extension-methods")]
public class Tests
{
    [Fact]
    public void TestIsPositive()
    {
        Assert.True(5.IsPositive());
        Assert.False((-1).IsPositive());
    }
}
