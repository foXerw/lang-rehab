namespace _12_oop_class;
public class ExGreeter
{
    public string Name { get; }
    public ExGreeter(string name) => Name = name;
    public string Greet() => $"Hello, {Name}!";
}
