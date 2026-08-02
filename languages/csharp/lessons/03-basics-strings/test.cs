namespace _03_basics_strings;

using Xunit;

[Trait("Lesson", "03-basics-strings")]
public class Tests
{
    [Fact]
    public void TestShout()
    {
        Assert.Equal("HI!", Exercise.Shout("hi"));
        Assert.Equal("HELLO!", Exercise.Shout("hello"));
    }
}
