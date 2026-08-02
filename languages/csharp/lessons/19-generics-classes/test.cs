namespace _19_generics_classes;
using Xunit;
[Trait("Lesson","19-generics-classes")]
public class Tests
{
    [Fact]
    public void TestBox()
    {
        var b = new Box<int>(42);
        Assert.Equal(42, b.Get());
    }
}
