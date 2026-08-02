namespace _09_collections_linq_select_where;

using Xunit;

[Trait("Lesson", "09-collections-linq-select-where")]
public class Tests
{
    [Fact]
    public void TestDoublePositives()
    {
        var r = Exercise.DoublePositives(new List<int>{-1,2,-3,4});
        Assert.Equal(new List<int>{4,8}, r);
    }
}
