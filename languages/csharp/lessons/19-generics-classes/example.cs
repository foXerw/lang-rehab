namespace _19_generics_classes;
public class Box<T>
{
    public T Value { get; }
    public Box(T v) { Value = v; }
    public T Get() => Value;
}
