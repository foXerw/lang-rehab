namespace _25_linq_query_syntax;

using Xunit;

[Trait("Lesson", "25-linq-query-syntax")]
public class Tests
{
    [Fact]
    public void TestBigSquares()
    {
        Assert.Equal(new(){9,16}, Exercise.BigSquares(new(){1,3,4}));
    }
}
