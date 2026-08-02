namespace _47_stdlib_reflection;

public static class Example
{
    public static string GetClassName<T>() => typeof(T).Name;
}
