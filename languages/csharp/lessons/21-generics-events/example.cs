namespace _21_generics_events;
public class ExPub
{
    public event Action<string>? OnMsg;
    public void Fire(string m) => OnMsg?.Invoke(m);
}
