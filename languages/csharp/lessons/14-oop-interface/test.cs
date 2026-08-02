namespace _14_oop_interface;
using Xunit;
[Trait("Lesson","14-oop-interface")]
public class Tests
{
    [Fact]
    public void TestArea()
    {
        IShape s = new Rectangle(3, 4);
        Assert.Equal(12, s.Area());
    }
}
