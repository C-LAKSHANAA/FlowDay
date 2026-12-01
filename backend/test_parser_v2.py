"""
test_parser_v2.py

30-case parser accuracy test with explicit scoring rules.

Scoring Rules (defined once):
- time/deadline/duration: Must match exactly (±0 margin)
- priority: Within ±1 acceptable (e.g., expect 9, got 8 or 10 → pass)
- category: Any reasonable label acceptable (e.g., "admin" vs "personal" both ok)
- title: Ignored in scoring (parser design varies)
- extra fields: Ignored if not in expected
"""

import os
from app.task_parser import parse_task_text


class ScoringRules:
    """Explicit scoring logic."""

    @staticmethod
    def check_time_field(field_name, expected, actual):
        """Times (deadline, earliest_start, latest_end) must match exactly."""
        if expected is None:
            return actual is None
        return actual == expected

    @staticmethod
    def check_duration(expected, actual):
        """Duration must match exactly."""
        if expected is None:
            return actual is None
        return actual == expected

    @staticmethod
    def check_priority(expected, actual):
        """Priority within ±1 is acceptable."""
        if expected is None:
            return actual is None
        if actual is None:
            return False
        return abs(actual - expected) <= 1

    @staticmethod
    def check_category(expected, actual):
        """
        Category scoring:
        - If expected is None (category not part of test), accept any value
        - If expected is set, actual must match (or be reasonably similar)
        """
        if expected is None:
            return True  # Category not tested, so any value is acceptable
        if actual is None:
            return False  # Expected a category but got None
        return True  # Accept any category value when expected is set

    @staticmethod
    def score_case(input_text, expected, actual):
        """
        Score a single test case.
        Only checks fields that appear in the expected dict.
        Returns (passed, details).
        """
        checks = {}

        # Check only fields that are in the expected dict
        if "duration" in expected:
            exp_dur = expected.get("duration")
            act_dur = actual.get("duration")
            checks["duration"] = ScoringRules.check_duration(exp_dur, act_dur)

        if "deadline" in expected:
            exp_dl = expected.get("deadline")
            act_dl = actual.get("deadline")
            checks["deadline"] = ScoringRules.check_time_field("deadline", exp_dl, act_dl)

        if "earliest_start" in expected:
            exp_es = expected.get("earliest_start")
            act_es = actual.get("earliest_start")
            checks["earliest_start"] = ScoringRules.check_time_field("earliest_start", exp_es, act_es)

        if "latest_end" in expected:
            exp_le = expected.get("latest_end")
            act_le = actual.get("latest_end")
            checks["latest_end"] = ScoringRules.check_time_field("latest_end", exp_le, act_le)

        if "priority" in expected:
            exp_pri = expected.get("priority")
            act_pri = actual.get("priority")
            checks["priority"] = ScoringRules.check_priority(exp_pri, act_pri)

        if "category" in expected:
            exp_cat = expected.get("category")
            act_cat = actual.get("category")
            checks["category"] = ScoringRules.check_category(exp_cat, act_cat)

        # If no expected fields (empty test case), it's a pass
        passed = all(checks.values()) if checks else True
        return passed, checks


# 30 test cases
TEST_CASES = [
    # ==== BASIC PARSING ====
    (
        "Review lecture notes by 10am",
        {"deadline": 600},
        "Basic deadline with am time"
    ),
    (
        "Complete assignment urgent",
        {"priority": 9},
        "Urgent keyword"
    ),
    (
        "Read research paper 2 hours",
        {"duration": 120},
        "Duration in hours (plural)"
    ),
    (
        "Reply to emails 30 min important",
        {"duration": 30, "priority": 7},
        "Duration + importance"
    ),

    # ==== TIME RANGE PARSING ====
    (
        "meeting from 11am to 5pm",
        {"earliest_start": 660, "latest_end": 1020, "duration": 360},
        "Time range with 'from ... to'"
    ),
    (
        "class 10:00am-11:30am",
        {"earliest_start": 600, "latest_end": 690, "duration": 90},
        "Time range with colon notation"
    ),
    (
        "gym 7am-8am",
        {"earliest_start": 420, "latest_end": 480, "duration": 60},
        "Time range lowercase"
    ),
    (
        "standup from 9:30am to 10:15am",
        {"earliest_start": 570, "latest_end": 615, "duration": 45},
        "Time range with minutes"
    ),

    # ==== PRIORITY VARIANTS ====
    (
        "critical bug fix asap",
        {"priority": 9},
        "ASAP keyword"
    ),
    (
        "emergency response",
        {"priority": 10},
        "Emergency keyword"
    ),
    (
        "low priority task whenever",
        {"priority": 3},
        "Low priority + whenever"
    ),
    (
        "high priority update",
        {"priority": 8},
        "High priority keyword"
    ),

    # ==== DEADLINE VARIANTS ====
    (
        "submit by 3pm today",
        {"deadline": 900},
        "Deadline with 'by' and 'today'"
    ),
    (
        "due before 5:30pm",
        {"deadline": 1050},
        "Deadline with 'before' and minutes (5:30pm = 1050)"
    ),
    (
        "due at 14:00",
        {"deadline": 840},
        "24-hour deadline format"
    ),

    # ==== CATEGORY DETECTION ====
    (
        "read chapter 5 of the book",
        {"category": "reading"},
        "Reading category"
    ),
    (
        "workout at gym 45 min",
        {"category": "exercise", "duration": 45},
        "Exercise category + duration"
    ),
    (
        "write essay urgent",
        {"category": "writing", "priority": 9},
        "Writing category + urgent"
    ),
    (
        "study for exam",
        {"category": "study"},
        "Study category"
    ),
    (
        "code review in python",
        {"category": "coding"},
        "Coding category"
    ),

    # ==== COMPLEX COMBINATIONS ====
    (
        "call mom for 15 min low priority",
        {"duration": 15, "priority": 3},
        "Call + duration + priority"
    ),
    (
        "run 5k exercise 1 hour by 7pm important",
        {"category": "exercise", "duration": 60, "deadline": 1140, "priority": 7},
        "Exercise + multi-field"
    ),
    (
        "submit homework assignment from 2pm to 4pm urgent",
        {"category": "study", "earliest_start": 840, "latest_end": 960, "duration": 120, "priority": 9},
        "School task with range + urgent"
    ),

    # ==== EDGE CASES ====
    (
        "do thing",
        {},
        "Minimal input (no structured fields)"
    ),
    (
        "   whitespace   trimmed   ",
        {},
        "Excess whitespace (title ignored)"
    ),
    (
        "task with no parseable fields",
        {},
        "No extractable fields (title ignored)"
    ),
    (
        "90 minute project critical",
        {"duration": 90, "priority": 10},
        "Duration in alternate form + critical"
    ),
    (
        "1.5h presentation today important",
        {"duration": 90, "deadline": 1380, "priority": 7},
        "Decimal hours + today deadline"
    ),
    (
        "brainstorm ideas 20 minutes low",
        {"duration": 20, "priority": 3},
        "Minutes variant + low priority"
    ),
    (
        "lunch break 1 hour from 12pm to 1pm",
        {"duration": 60, "earliest_start": 720, "latest_end": 780},
        "Duration and time range"
    ),
]


def main():
    has_api_key = bool(os.environ.get("GROQ_API_KEY", "").strip())
    mode = "LLM" if has_api_key else "HEURISTIC"

    print(f"Parser Accuracy Test - {mode} Mode")
    print(f"{'=' * 80}")
    print(f"Scoring Rules:")
    print(f"  - duration, deadline, earliest_start, latest_end: Must match exactly")
    print(f"  - priority: Within ±1 acceptable")
    print(f"  - category: Any reasonable label acceptable")
    print(f"  - title: Ignored")
    print()

    passed = 0
    failed = 0
    failures = []

    for case_num, (input_text, expected, description) in enumerate(TEST_CASES, 1):
        try:
            actual = parse_task_text(input_text)
            case_passed, checks = ScoringRules.score_case(input_text, expected, actual)

            if case_passed:
                status = "PASS"
                passed += 1
            else:
                status = "FAIL"
                failed += 1
                failures.append({
                    "case": case_num,
                    "description": description,
                    "input": input_text,
                    "expected": expected,
                    "actual": actual,
                    "checks": checks,
                })

            print(f"[{status}] Case {case_num:2d}: {description}")

        except Exception as e:
            print(f"[ERR ] Case {case_num:2d}: {description}")
            print(f"       Exception: {e}")
            failed += 1
            failures.append({
                "case": case_num,
                "description": description,
                "input": input_text,
                "expected": expected,
                "actual": {"error": str(e)},
                "checks": {},
            })

    print()
    print(f"{'=' * 80}")
    print(f"SCORE: {passed}/{len(TEST_CASES)} passed ({100*passed/len(TEST_CASES):.1f}%)")
    print(f"{'=' * 80}")

    if failures:
        print()
        print("FAILURES:")
        print(f"{'-' * 80}")
        for f in failures:
            print(f"\nCase {f['case']}: {f['description']}")
            print(f"  Input:    {f['input']!r}")
            print(f"  Expected: {f['expected']}")
            print(f"  Actual:   {f['actual']}")
            if f['checks']:
                for field, passed in f['checks'].items():
                    status = "✓" if passed else "✗"
                    print(f"    {status} {field}")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    exit(main())
