namespace _21_generics_events;
public class Publisher
{
    public event Action<string>? OnMessage;
    public void Trigger(string m) => OnMessage?.Invoke(m);
}
