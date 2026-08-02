namespace _20_generics_delegates;

public static class Example
{
    public static int Apply(Func<int,int> f, int x) => f(x);
}
