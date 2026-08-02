namespace _14_oop_interface;

public interface IShape { int Area(); }

public class Rectangle : IShape
{
    public int Width { get; }
    public int Height { get; }
    public Rectangle(int w, int h) { Width = w; Height = h; }
    public int Area()
    {
        // TODO: return Width * Height;
        return 0;
    }
}
