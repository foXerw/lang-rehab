namespace _04_basics_control_flow;

using Xunit;

[Trait("Lesson", "04-basics-control-flow")]
public class Tests
{
    [Fact]
    public void TestFizzBuzz()
    {
        Assert.Equal("1", Exercise.FizzBuzz(1));
        Assert.Equal("Fizz", Exercise.FizzBuzz(3));
        Assert.Equal("Buzz", Exercise.FizzBuzz(5));
        Assert.Equal("FizzBuzz", Exercise.FizzBuzz(15));
    }
}
