namespace _44_stdlib_file_io;

using Xunit;

[Trait("Lesson", "44-stdlib-file-io")]
public class Tests
{
    [Fact]
    public void TestReadFile()
    {
        // Just verify it handles missing files
        Assert.Equal("", Exercise.ReadFileContent("/nonexistent/file.txt"));
    }
}
