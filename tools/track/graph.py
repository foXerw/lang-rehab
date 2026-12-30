"""Dependency-graph algorithms over lessons."""
from __future__ import annotations

from track.model import Lesson


def recommended_order(lessons: list[Lesson]) -> list[Lesson]:
    """Topologically sort lessons by prerequisites; tie-break by (order, dir)."""
    by_id = {l.id: l for l in lessons}
    if len(by_id) != len(lessons):
        raise ValueError("duplicate lesson id")
    for lesson in lessons:
        for prereq in lesson.prerequisites:
            if prereq not in by_id:
                raise ValueError(f"{lesson.id}: unknown prerequisite {prereq!r}")

    visited: dict[str, int] = {}  # id -> 0 visiting, 1 done
    order: list[Lesson] = []

    def key(lesson: Lesson):
        return (lesson.order, lesson.dir)

    sorted_lessons = sorted(lessons, key=key)

    def visit(node: Lesson, stack: list[str]):
        state = visited.get(node.id)
        if state == 1:
            return
        if state == 0:
            cycle = " -> ".join(stack + [node.id])
            raise ValueError(f"prerequisite cycle: {cycle}")
        visited[node.id] = 0
        for prereq_id in node.prerequisites:
            visit(by_id[prereq_id], stack + [node.id])
        visited[node.id] = 1
        order.append(node)

    for lesson in sorted_lessons:
        visit(lesson, [])

    return order


def is_unlocked(lesson: Lesson, passed_ids: set[str]) -> bool:
    return all(p in passed_ids for p in lesson.prerequisites)


def next_lesson(lessons: list[Lesson], passed_ids: set[str]) -> Lesson | None:
    for lesson in recommended_order(lessons):
        if lesson.id not in passed_ids and is_unlocked(lesson, passed_ids):
            return lesson
    return None
