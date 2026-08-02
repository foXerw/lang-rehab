namespace _10_collections_linq_aggregate;

using Xunit;

[Trait("Lesson", "10-collections-linq-aggregate")]
public class Tests
{
    [Fact]
    public void TestMaxOf()
    {
        Assert.Equal(5, Exercise.MaxOf(new List<int>{3,1,5,2}));
    }
}
