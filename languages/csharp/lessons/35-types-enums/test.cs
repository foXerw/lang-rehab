namespace _35_types_enums;
using Xunit;
[Trait("Lesson","35-types-enums")]
public class Tests
{
    [Fact]
    public void TestDescribe()
    {
        Assert.Equal("red", Exercise.DescribeColor(Color.Red));
        Assert.Equal("other", Exercise.DescribeColor(Color.Blue));
    }
}
