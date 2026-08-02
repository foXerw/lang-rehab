namespace _08_collections_dictionary;

using Xunit;

[Trait("Lesson", "08-collections-dictionary")]
public class Tests
{
    [Fact]
    public void TestGetOrZero()
    {
        var d = new Dictionary<string,int>{{"a",1}};
        Assert.Equal(1, Exercise.GetOrZero(d, "a"));
        Assert.Equal(0, Exercise.GetOrZero(d, "missing"));
    }
}
