"""One training policy shared by the command line and local workbench."""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from track.graph import is_unlocked, recommended_order
from track.model import Language, Lesson
from track.report import ProgressStore
from track.runner import Result

INTERVALS = (1, 3, 7, 14, 30)


def status(lesson: Lesson, progress: ProgressStore, today: date) -> str:
    entry = progress.data.get(lesson.id, {})
    if progress.is_done(lesson.id):
        due = entry.get("due")
        return "review" if due and due <= today.isoformat() else "passed"
    if entry.get("attempts"):
        return "retry"
    return "new"


def plan(lang: Language, progress: ProgressStore, today: date) -> list[Lesson]:
    """Retries, oldest reviews, then new lessons assuming earlier steps succeed."""
    ordered = recommended_order(lang.lessons)
    groups = {"retry": [], "review": [], "new": [], "passed": []}
    for lesson in ordered:
        groups[status(lesson, progress, today)].append(lesson)
    reviews = sorted(groups["review"], key=lambda x: progress.data[x.id]["due"])
    return groups["retry"] + reviews + groups["new"]


def record_result(path: Path, lesson: Lesson, result: Result, today: date,
                  *, batch: bool = False) -> None:
    """Batch checks verify the course, not a recall attempt or a review session."""
    if not result.graded:
        return
    if batch and not result.ok:
        return
    progress = ProgressStore(path)
    old = progress.data.get(lesson.id, {})
    if batch and progress.is_done(lesson.id):
        return
    stage = old.get("stage", 0)
    if not result.ok:
        stage = 0
        due = None
    elif progress.is_done(lesson.id) and (old.get("due") or "") > today.isoformat():
        due = old["due"]  # rerunning today must not advance the schedule
    else:
        if progress.is_done(lesson.id) and old.get("due"):
            stage = min(stage + 1, len(INTERVALS) - 1)
        due = (today + timedelta(days=INTERVALS[stage])).isoformat()
    progress.record(lesson.id, result.ok, datetime.now(timezone.utc).isoformat(), manual="todo")
    progress.data[lesson.id].update(
        stage=stage, due=due, attempts=old.get("attempts", 0) + int(not batch),
        last_day=today.isoformat(),
    )
    progress.save()


def snapshot(languages: list[Language], progress: ProgressStore, today: date) -> dict:
    passed = progress.passed_ids()
    return {
        "today": today.isoformat(),
        "plans": {lang.key: [x.id for x in plan(lang, progress, today)] for lang in languages},
        "lessons": {
            x.id: {
                "state": status(x, progress, today),
                "ready": is_unlocked(x, passed),
                "due": progress.data.get(x.id, {}).get("due"),
                "attempts": progress.data.get(x.id, {}).get("attempts", 0),
                "day": progress.data.get(x.id, {}).get("last_day"),
            } for lang in languages for x in lang.lessons
        },
    }
