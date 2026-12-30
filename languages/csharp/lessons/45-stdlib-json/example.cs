namespace _45_stdlib_json;

using System.Text.Json;

public static class Exercise
{
    public static string ToJson(int value) => JsonSerializer.Serialize(value);
}
