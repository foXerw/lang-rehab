namespace _33_errors_using_idisposable;
using Xunit;
[Trait("Lesson","33-errors-using-idisposable")]
public class Tests
{
    [Fact]
    public void TestUseResource()
    {
        Assert.Equal("active", Exercise.UseResource());
    }
}
