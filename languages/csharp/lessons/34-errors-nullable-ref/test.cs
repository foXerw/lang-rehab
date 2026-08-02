namespace _34_errors_nullable_ref;

using Xunit;

[Trait("Lesson", "34-errors-nullable-ref")]
public class Tests
{
    [Fact]
    public void TestParse()
    {
        Assert.Equal(42, Exercise.ParseIntOrNull("42"));
        Assert.Null(Exercise.ParseIntOrNull("abc"));
    }
}
