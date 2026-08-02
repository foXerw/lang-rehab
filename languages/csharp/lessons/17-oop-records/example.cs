namespace _17_oop_records;
public class ExPoint
{
    public int X { get; init; }
    public int Y { get; init; }
    public double DistanceTo(ExPoint o) => Math.Sqrt(Math.Pow(X-o.X,2)+Math.Pow(Y-o.Y,2));
}
