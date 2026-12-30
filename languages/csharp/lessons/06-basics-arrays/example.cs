namespace _06_basics_arrays;

public static class Exercise
{
    public static int SumArray(int[] arr)
    {
        int s = 0;
        foreach (var x in arr) s += x;
        return s;
    }
}
