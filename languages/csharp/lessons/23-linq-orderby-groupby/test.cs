namespace _23_linq_orderby_groupby;

using Xunit;

[Trait("Lesson", "23-linq-orderby-groupby")]
public class Tests
{
    [Fact]
    public void TestSortDesc()
    {
        Assert.Equal(new(){5,3,1}, Exercise.SortDesc(new(){3,1,5}));
    }
}
