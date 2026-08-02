from exercise import Point

def test_distance():
    assert Point(0,0).distance_to(Point(3,4)) == 5.0
    assert Point(1,1).distance_to(Point(1,1)) == 0.0
