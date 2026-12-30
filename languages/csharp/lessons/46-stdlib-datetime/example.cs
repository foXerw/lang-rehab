namespace _46_stdlib_datetime;

public static class Exercise
{
    public static int DaysFromNow(DateTime future) => (future.Date - DateTime.Today).Days;
}
