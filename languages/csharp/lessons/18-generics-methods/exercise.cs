namespace _18_generics_methods;

public static class Exercise
{
    public static T Max<T>(T a, T b) where T : IComparable<T>
    {
        // TODO: return a.CompareTo(b) >= 0 ? a : b;
        return a;
    }
}
