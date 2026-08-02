namespace _14_oop_interface;
public class ExRect : IShape
{
    public int W { get; }
    public int H { get; }
    public ExRect(int w, int h) { W = w; H = h; }
    public int Area() => W * H;
}
