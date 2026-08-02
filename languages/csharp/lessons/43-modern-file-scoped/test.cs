namespace _43_modern_file_scoped;

using Xunit;

[Trait("Lesson", "43-modern-file-scoped")]
public class Tests
{
    [Fact]
    public void TestYear()
    {
        Assert.True(Exercise.CurrentYear() >= 2024);
    }
}
