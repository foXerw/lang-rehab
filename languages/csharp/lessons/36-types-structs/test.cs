namespace _36_types_structs;
using Xunit;
[Trait("Lesson","36-types-structs")]
public class Tests
{
    [Fact]
    public void TestDist()
    {
        Assert.Equal(5.0, Exercise.PointDistance(new(0,0), new(3,4)), 1);
    }
}
