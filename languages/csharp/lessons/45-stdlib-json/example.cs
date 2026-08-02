namespace _45_stdlib_json;

using System.Text.Json;

public static class Example
{
    public static string ToJson(int value) => JsonSerializer.Serialize(value);
}
