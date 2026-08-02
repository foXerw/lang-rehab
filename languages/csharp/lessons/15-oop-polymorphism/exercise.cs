namespace _15_oop_polymorphism;

public class AnimalP { public virtual string Speak() => "..."; }
public class DogP : AnimalP { public override string Speak() => "Woof"; }

public static class Exercise
{
    public static string Describe(AnimalP a)
    {
        // TODO: return a.Speak();
        return "";
    }
}
