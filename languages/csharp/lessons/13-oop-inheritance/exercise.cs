namespace _13_oop_inheritance;

public class Animal
{
    public virtual string Speak() => "...";
}

public class Dog : Animal
{
    public override string Speak()
    {
        // TODO: return "Woof";
        return "";
    }
}
