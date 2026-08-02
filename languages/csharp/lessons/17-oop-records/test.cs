namespace _17_oop_records;
using Xunit;
[Trait("Lesson","17-oop-records")]
public class Tests
{
    [Fact]
    public void TestDistance()
    {
        var p1 = new PointR{X=0,Y=0};
        var p2 = new PointR{X=3,Y=4};
        Assert.Equal(5.0, p1.DistanceTo(p2), 1);
    }
}
