namespace _31_errors_try_catch;

public static class Exercise
{
    public static string SafeDivide(int a, int b)
    {
        try { return (a / b).ToString(); }
        catch (DivideByZeroException) { return "error"; }
    }
}
