namespace _19_generics_classes;

public class Box<T>
{
    public T Value { get; }
    public Box(T value) { Value = value; }
    public T Get()
    {
        // TODO: return Value;
        return default!;
    }
}
