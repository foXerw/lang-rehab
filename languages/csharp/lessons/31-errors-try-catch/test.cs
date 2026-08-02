namespace _31_errors_try_catch;

using Xunit;

[Trait("Lesson", "31-errors-try-catch")]
public class Tests
{
    [Fact]
    public void TestSafeDivide()
    {
        Assert.Equal("5", Exercise.SafeDivide(10, 2));
        Assert.Equal("error", Exercise.SafeDivide(10, 0));
    }
}
