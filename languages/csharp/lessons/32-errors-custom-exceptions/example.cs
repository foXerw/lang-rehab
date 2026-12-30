namespace _32_errors_custom_exceptions;

public static class Exercise
{
    public static void ValidateAge(int age)
    {
        if (age < 0) throw new ArgumentException("negative");
    }
}
