namespace _32_errors_custom_exceptions;

using Xunit;

[Trait("Lesson", "32-errors-custom-exceptions")]
public class Tests
{
    [Fact]
    public void TestValidate()
    {
        Exercise.ValidateAge(25);
        Assert.Throws<ArgumentException>(() => Exercise.ValidateAge(-1));
    }
}
