namespace _20_generics_delegates;

using Xunit;

[Trait("Lesson", "20-generics-delegates")]
public class Tests
{
    [Fact]
    public void TestApply()
    {
        Assert.Equal(6, Exercise.Apply(x => x * 2, 3));
    }
}
