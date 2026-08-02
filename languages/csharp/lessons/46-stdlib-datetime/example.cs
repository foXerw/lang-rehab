namespace _46_stdlib_datetime;

public static class Example
{
    public static int DaysFromNow(DateTime future) => (future - DateTime.Now).Days;
}
