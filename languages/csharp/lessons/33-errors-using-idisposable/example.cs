namespace _33_errors_using_idisposable;
public static class ExUse
{
    public static string UseResource()
    {
        using var r = new FakeResource();
        return r.Tag;
    }
}
