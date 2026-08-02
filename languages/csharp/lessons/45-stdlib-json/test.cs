namespace _45_stdlib_json;

using Xunit;

[Trait("Lesson", "45-stdlib-json")]
public class Tests
{
    [Fact]
    public void TestToJson()
    {
        Assert.Equal("42", Exercise.ToJson(42));
    }
}
