namespace _41_modern_target_typeded;

using Xunit;

[Trait("Lesson", "41-modern-target-typeded")]
public class Tests
{
    [Fact]
    public void TestCreate()
    {
        Assert.Equal(new[]{1,2,3}, Exercise.CreateList());
    }
}
