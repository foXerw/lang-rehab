namespace _16_oop_properties;
using Xunit;
[Trait("Lesson","16-oop-properties")]
public class Tests
{
    [Fact]
    public void TestClamp()
    {
        var c = new ClampedInt();
        c.Value = 10; Assert.Equal(10, c.Value);
        c.Value = -5; Assert.Equal(0, c.Value);
    }
}
