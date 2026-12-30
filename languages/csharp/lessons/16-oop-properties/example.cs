namespace _16_oop_properties;
public class ClampedInt
{
    private int _v = 0;
    public int Value { get => _v; set => _v = value >= 0 ? value : 0; }
}
