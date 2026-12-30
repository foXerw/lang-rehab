namespace _44_stdlib_file_io;

using Xunit;

[Trait("Lesson", "44-stdlib-file-io")]
public class Tests
{
    [Fact]
    public void TestReadFile()
    {
        var path = Path.GetTempFileName();
        try
        {
            File.WriteAllText(path, "hello");
            Assert.Equal("hello", Exercise.ReadFileContent(path));
        }
        finally { File.Delete(path); }
        Assert.Equal("", Exercise.ReadFileContent(path));
    }
}
