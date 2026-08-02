namespace _36_types_structs;

public struct Point2D
{
    public int X { get; }
    public int Y { get; }
    public Point2D(int x, int y) { X = x; Y = y; }
}

public static class Exercise
{
    public static double PointDistance(Point2D a, Point2D b)
    {
        // TODO: return Math.Sqrt(Math.Pow(a.X-b.X,2)+Math.Pow(a.Y-b.Y,2));
        return 0;
    }
}
