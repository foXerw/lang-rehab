namespace _37_types_tuples;

using Xunit;

[Trait("Lesson", "37-types-tuples")]
public class Tests
{
    [Fact]
    public void TestMinMax()
    {
        var (mn, mx) = Exercise.MinMax(new(){3,1,5});
        Assert.Equal(1, mn);
        Assert.Equal(5, mx);
    }
}
