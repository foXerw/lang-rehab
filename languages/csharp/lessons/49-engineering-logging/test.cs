namespace _49_engineering_logging;

using Xunit;

[Trait("Lesson", "49-engineering-logging")]
public class Tests
{
    [Fact]
    public void TestFormatLog()
    {
        Assert.Equal("[INFO] hello", Exercise.FormatLog("INFO", "hello"));
    }
}
