namespace _11_collections_ienumerable;

public static class Exercise
{
    public static IEnumerable<int> EvensUpTo(int n)
    {
        for (int i = 0; i < n; i += 2) yield return i;
    }
}
