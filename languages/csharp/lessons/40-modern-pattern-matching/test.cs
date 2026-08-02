namespace _40_modern_pattern_matching;

using Xunit;

[Trait("Lesson", "40-modern-pattern-matching")]
public class Tests
{
    [Fact]
    public void TestClassify()
    {
        Assert.Equal("int:42", Exercise.Classify(42));
        Assert.Equal("str:hi", Exercise.Classify("hi"));
        Assert.Equal("other", Exercise.Classify(3.14));
    }
}
