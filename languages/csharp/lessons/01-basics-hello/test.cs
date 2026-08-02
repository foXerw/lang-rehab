namespace _01_basics_hello;

using Xunit;

[Trait("Lesson", "01-basics-hello")]
public class Tests
{
    [Fact]
    public void TestGreet()
    {
        Assert.Equal("Hello, Ada!", Exercise.Greet("Ada"));
        Assert.Equal("Hello, World!", Exercise.Greet("World"));
    }
}
