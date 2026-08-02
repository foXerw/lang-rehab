namespace _15_oop_polymorphism;
using Xunit;
[Trait("Lesson","15-oop-polymorphism")]
public class Tests
{
    [Fact]
    public void TestDescribe()
    {
        Assert.Equal("Woof", Exercise.Describe(new DogP()));
        Assert.Equal("...", Exercise.Describe(new AnimalP()));
    }
}
