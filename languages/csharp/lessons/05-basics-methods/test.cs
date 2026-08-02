namespace _05_basics_methods;

using Xunit;

[Trait("Lesson", "05-basics-methods")]
public class Tests
{
    [Fact]
    public void TestSquare()
    {
        Assert.Equal(25, Exercise.Square(5));
        Assert.Equal(0, Exercise.Square(0));
        Assert.Equal(9, Exercise.Square(-3));
    }
}
