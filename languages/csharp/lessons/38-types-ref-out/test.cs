namespace _38_types_ref_out;

using Xunit;

[Trait("Lesson", "38-types-ref-out")]
public class Tests
{
    [Fact]
    public void TestTryParse()
    {
        Assert.True(Exercise.TryParseInt("42", out var v));
        Assert.Equal(42, v);
        Assert.False(Exercise.TryParseInt("x", out _));
    }
}
