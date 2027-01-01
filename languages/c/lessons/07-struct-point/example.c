typedef struct { int x, y; } Point;

Point move(Point p, int dx, int dy) {
    p.x += dx;
    p.y += dy;
    return p;
}
