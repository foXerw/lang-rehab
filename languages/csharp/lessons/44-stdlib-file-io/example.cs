namespace _44_stdlib_file_io;

public static class Example
{
    public static string ReadFileContent(string path) => File.Exists(path) ? File.ReadAllText(path) : "";
}
