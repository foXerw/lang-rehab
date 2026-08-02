namespace _13_oop_inheritance;
using Xunit;
[Trait("Lesson","13-oop-inheritance")]
public class Tests
{
    [Fact]
    public void TestSpeak()
    {
        Assert.Equal("Woof", new Dog().Speak());
        Assert.Equal("...", new Animal().Speak());
    }
}
