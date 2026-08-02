namespace _12_oop_class;
using Xunit;
[Trait("Lesson","12-oop-class")]
public class Tests
{
    [Fact]
    public void TestGreet()
    {
        Assert.Equal("Hello, Ada!", new Greeter("Ada").Greet());
    }
}
