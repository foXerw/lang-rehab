namespace _19_generics_classes;
public class ExBox<T>
{
    public T Value { get; }
    public ExBox(T v) { Value = v; }
    public T Get() => Value;
}
