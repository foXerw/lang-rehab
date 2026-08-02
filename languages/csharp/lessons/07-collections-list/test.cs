namespace _07_collections_list;

using Xunit;

[Trait("Lesson", "07-collections-list")]
public class Tests
{
    [Fact]
    public void TestEvens()
    {
        var r = Exercise.Evens(new List<int>{1,2,3,4,5});
        Assert.Equal(new List<int>{2,4}, r);
    }
}
