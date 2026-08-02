namespace _32_errors_custom_exceptions;

public static class Example
{
    public static void ValidateAge(int age)
    {
        if (age < 0) throw new ArgumentException("negative");
    }
}
