import pytest

from track.graph import is_unlocked, next_lesson, recommended_order
from track.model import Lesson


def L(id, prereqs=(), order=0, track="t", dir=None):
    return Lesson(
        id=id, title=id, track=track, order=order, prerequisites=list(prereqs),
        introduced="x", objective="", tags=[], dir=dir or id, lang="x", path=None,
    )


def test_recommended_order_respects_prereqs():
    a = L("a")
    b = L("b", prereqs=["a"])
    c = L("c", prereqs=["b"])
    ordered = [l.id for l in recommended_order([c, b, a])]
    assert ordered == ["a", "b", "c"]


def test_recommended_order_tiebreak():
    a = L("a", order=2, dir="02-a")
    b = L("b", order=1, dir="01-b")
    ordered = [l.id for l in recommended_order([a, b])]
    assert ordered == ["b", "a"]


def test_recommended_order_cycle_raises():
    a = L("a", prereqs=["b"])
    b = L("b", prereqs=["a"])
    with pytest.raises(ValueError):
        recommended_order([a, b])


def test_recommended_order_missing_prereq_raises():
    a = L("a", prereqs=["nope"])
    with pytest.raises(ValueError):
        recommended_order([a])


def test_is_unlocked():
    a = L("a")
    b = L("b", prereqs=["a"])
    assert is_unlocked(a, set()) is True
    assert is_unlocked(b, set()) is False
    assert is_unlocked(b, {"a"}) is True


def test_next_lesson_skips_locked_and_passed():
    a = L("a")
    b = L("b", prereqs=["a"])
    c = L("c", prereqs=["b"])
    # nothing passed -> next is a
    assert next_lesson([a, b, c], set()).id == "a"
    # a passed -> b unlocked, next is b
    assert next_lesson([a, b, c], {"a"}).id == "b"
    # a and b passed -> c
    assert next_lesson([a, b, c], {"a", "b"}).id == "c"
    # all passed -> None
    assert next_lesson([a, b, c], {"a", "b", "c"}) is None
