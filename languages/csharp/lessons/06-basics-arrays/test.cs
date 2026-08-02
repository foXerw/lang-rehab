namespace _06_basics_arrays;

using Xunit;

[Trait("Lesson", "06-basics-arrays")]
public class Tests
{
    [Fact]
    public void TestSumArray()
    {
        Assert.Equal(6, Exercise.SumArray(new[]{1,2,3}));
        Assert.Equal(0, Exercise.SumArray(new int[0]));
        Assert.Equal(42, Exercise.SumArray(new[]{42}));
    }
}
