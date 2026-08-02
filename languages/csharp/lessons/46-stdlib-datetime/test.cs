namespace _46_stdlib_datetime;

using Xunit;

[Trait("Lesson", "46-stdlib-datetime")]
public class Tests
{
    [Fact]
    public void TestDaysFromNow()
    {
        var tomorrow = DateTime.Now.AddDays(1);
        Assert.Equal(1, Exercise.DaysFromNow(tomorrow));
    }
}
