namespace _11_collections_ienumerable;

using Xunit;

[Trait("Lesson", "11-collections-ienumerable")]
public class Tests
{
    [Fact]
    public void TestEvensUpTo()
    {
        Assert.Equal(new List<int>{0,2,4}, Exercise.EvensUpTo(6).ToList());
        Assert.Empty(Exercise.EvensUpTo(0).ToList());
    }
}
