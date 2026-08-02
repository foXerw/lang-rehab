namespace _24_linq_deferred;

using Xunit;

[Trait("Lesson", "24-linq-deferred")]
public class Tests
{
    [Fact]
    public void TestGetEvens()
    {
        var src = new List<int>{1,2,3};
        var result = Exercise.GetEvens(src);
        src.Add(4);
        Assert.Equal(new(){2,4}, result.ToList());
    }
}
