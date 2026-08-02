namespace _21_generics_events;
using Xunit;
[Trait("Lesson","21-generics-events")]
public class Tests
{
    [Fact]
    public void TestTrigger()
    {
        string? received = null;
        var p = new Publisher();
        p.OnMessage += m => received = m;
        p.Trigger("hello");
        Assert.Equal("hello", received);
    }
}
