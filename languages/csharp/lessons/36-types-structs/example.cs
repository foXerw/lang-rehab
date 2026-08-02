namespace _36_types_structs;
public static class ExDist
{
    public static double PointDistance(Point2D a, Point2D b) => Math.Sqrt(Math.Pow(a.X-b.X,2)+Math.Pow(a.Y-b.Y,2));
}
