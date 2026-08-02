namespace _33_errors_using_idisposable;

public class FakeResource : IDisposable
{
    public string Tag => "active";
    public void Dispose() { }
}

public static class Exercise
{
    public static string UseResource()
    {
        // TODO: using var r = new FakeResource(); return r.Tag;
        return "";
    }
}
