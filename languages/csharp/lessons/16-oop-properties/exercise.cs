namespace _16_oop_properties;

public class ClampedInt
{
    private int _value = 0;
    public int Value
    {
        get => _value;
        set => _value = value >= 0 ? value : 0;
    }
}
