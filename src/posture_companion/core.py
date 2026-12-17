"""Core of ARA 1130 Posture Companion.

Tracks daily posture-care routines from records the user provides:
region checks (neck/shoulders/back/hips), breaks done vs goal,
sitting minutes and self-reported discomfort (0-10). It computes
adherence, streaks, per-region care, discomfort trend, a suggested
reminder/break interval and plain recommendations.

This is a routine tracker, NOT medical advice or diagnosis.
"""
from datetime import date, timedelta

REGIONS = ("neck", "shoulders", "back", "hips")
REFERENCE_DATE = "2026-12-17"


def _parse_date(value):
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise ValueError(f"bad date: {value!r} (expected YYYY-MM-DD)")


def validate(records):
    if not isinstance(records, list) or not records:
        raise ValueError("no records")
    seen = set()
    for r in records:
        if not isinstance(r, dict):
            raise ValueError("record is not an object")
        d = _parse_date(r.get("date"))
        if d in seen:
            raise ValueError(f"duplicate date: {d.isoformat()}")
        seen.add(d)
        checks = r.get("checks")
        if not isinstance(checks, dict):
            raise ValueError(f"checks missing on {d.isoformat()}")
        for region in REGIONS:
            if not isinstance(checks.get(region), bool):
                raise ValueError(f"check {region} must be true/false on {d.isoformat()}")
        for field in ("breaks_done", "breaks_goal", "sitting_minutes"):
            v = r.get(field)
            if not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0:
                raise ValueError(f"{field} must be a number >= 0 on {d.isoformat()}")
        if int(r["breaks_goal"]) < 1:
            raise ValueError(f"breaks_goal must be >= 1 on {d.isoformat()}")
        if float(r["sitting_minutes"]) > 1440:
            raise ValueError(f"sitting_minutes over a day on {d.isoformat()}")
        discomfort = r.get("discomfort")
        if not isinstance(discomfort, (int, float)) or isinstance(discomfort, bool):
            raise ValueError(f"discomfort must be a number on {d.isoformat()}")
        if not 0 <= float(discomfort) <= 10:
            raise ValueError(f"discomfort must be 0-10 on {d.isoformat()}")


def _pct(part, whole):
    return round(100.0 * part / whole, 1) if whole else 0.0


def _day_checks_done(record):
    return sum(1 for region in REGIONS if record["checks"][region])


def _is_care_day(record):
    """A day counts for the streak with at least 3 of 4 region checks."""
    return _day_checks_done(record) >= 3


def _streaks(ordered):
    """Current streak (ending at the latest record) and longest streak.

    Only consecutive calendar days count; a missing day breaks the run.
    """
    longest = run = 0
    prev = None
    for r in ordered:
        d = _parse_date(r["date"])
        if _is_care_day(r) and (prev is None or d - prev == timedelta(days=1)):
            run += 1
        elif _is_care_day(r):
            run = 1
        else:
            run = 0
        prev = d
        longest = max(longest, run)
    current = 0
    expected = None
    for r in reversed(ordered):
        d = _parse_date(r["date"])
        if expected is not None and d != expected:
            break
        if not _is_care_day(r):
            break
        current += 1
        expected = d - timedelta(days=1)
    return current, longest


def _region_status(pct):
    if pct >= 80:
        return "good"
    if pct >= 50:
        return "watch"
    return "needs_attention"


def _suggested_interval(avg_sitting, avg_discomfort, break_adherence):
    """Suggested minutes between break reminders, with a reason code."""
    if avg_discomfort >= 6 or avg_sitting >= 540:
        minutes, reason = 25, "high_discomfort_or_long_sitting"
    elif avg_discomfort >= 4 or avg_sitting >= 480:
        minutes, reason = 30, "moderate_discomfort_or_sitting"
    elif avg_discomfort >= 2.5 or avg_sitting >= 420 or break_adherence < 60:
        minutes, reason = 40, "mild_signals"
    else:
        minutes, reason = 50, "steady_routine"
    break_minutes = 5 if minutes <= 30 else 3
    return {"reminder_every_minutes": minutes,
            "break_minutes": break_minutes, "reason": reason}


def analyze(records):
    validate(records)
    ordered = sorted(records, key=lambda r: r["date"])
    days = len(ordered)

    checks_done = sum(_day_checks_done(r) for r in ordered)
    check_adherence = _pct(checks_done, days * len(REGIONS))
    breaks_done = sum(int(r["breaks_done"]) for r in ordered)
    breaks_goal = sum(int(r["breaks_goal"]) for r in ordered)
    break_adherence = _pct(breaks_done, breaks_goal)
    adherence = round((check_adherence + min(break_adherence, 100.0)) / 2, 1)

    regions = {}
    for region in REGIONS:
        done = sum(1 for r in ordered if r["checks"][region])
        pct = _pct(done, days)
        regions[region] = {"done": done, "days": days, "pct": pct,
                           "status": _region_status(pct)}
    weakest = min(REGIONS, key=lambda region: regions[region]["pct"])

    discomforts = [float(r["discomfort"]) for r in ordered]
    avg_discomfort = round(sum(discomforts) / days, 2)
    half = max(1, days // 2)
    first_avg = sum(discomforts[:half]) / half
    second_avg = sum(discomforts[-half:]) / half
    delta = round(second_avg - first_avg, 2)
    if delta <= -0.5:
        trend = "improving"
    elif delta >= 0.5:
        trend = "worsening"
    else:
        trend = "stable"

    sittings = [float(r["sitting_minutes"]) for r in ordered]
    avg_sitting = round(sum(sittings) / days, 1)
    current_streak, longest_streak = _streaks(ordered)

    last7 = ordered[-7:]
    last7_adherence = _pct(sum(_day_checks_done(r) for r in last7),
                           len(last7) * len(REGIONS))

    score = round(0.5 * check_adherence
                  + 0.3 * min(break_adherence, 100.0)
                  + 0.2 * (100.0 - avg_discomfort * 10.0), 1)

    suggestion = _suggested_interval(avg_sitting, avg_discomfort, break_adherence)

    recommendations = []
    if regions[weakest]["pct"] < 80:
        recommendations.append("focus_region_" + weakest)
    if break_adherence < 80:
        recommendations.append("more_breaks")
    if avg_sitting >= 480:
        recommendations.append("long_sitting")
    if trend == "worsening":
        recommendations.append("discomfort_rising")
    if discomforts[-1] >= 8 or (trend == "worsening" and avg_discomfort >= 6):
        recommendations.append("seek_professional")
    if current_streak >= 3:
        recommendations.append("keep_streak")
    if not recommendations:
        recommendations.append("steady_routine")

    return {
        "agent": "ara1130",
        "date": REFERENCE_DATE,
        "days": days,
        "from": ordered[0]["date"],
        "to": ordered[-1]["date"],
        "adherence_pct": adherence,
        "check_adherence_pct": check_adherence,
        "break_adherence_pct": break_adherence,
        "last7_check_adherence_pct": last7_adherence,
        "checks_done": checks_done,
        "checks_possible": days * len(REGIONS),
        "breaks_done": breaks_done,
        "breaks_goal": breaks_goal,
        "streak_days": current_streak,
        "longest_streak_days": longest_streak,
        "regions": regions,
        "weakest_region": weakest,
        "discomfort": {
            "average": avg_discomfort,
            "latest": discomforts[-1],
            "max": max(discomforts),
            "trend": trend,
            "delta": delta,
        },
        "sitting": {
            "average_minutes": avg_sitting,
            "max_minutes": max(sittings),
            "days_over_8h": sum(1 for s in sittings if s > 480),
        },
        "care_score": score,
        "suggestion": suggestion,
        "recommendations": recommendations,
        "records": [
            {"date": r["date"], "checks": dict(r["checks"]),
             "checks_done": _day_checks_done(r),
             "breaks_done": int(r["breaks_done"]),
             "breaks_goal": int(r["breaks_goal"]),
             "sitting_minutes": float(r["sitting_minutes"]),
             "discomfort": float(r["discomfort"])}
            for r in ordered
        ],
    }


def demo_records():
    """Fixed fictional 14-day routine ending at the reference date."""
    # date, neck, shoulders, back, hips, breaks_done/goal, sitting, discomfort
    rows = [
        ("2026-12-04", 1, 1, 0, 0, 3, 6, 520, 6),
        ("2026-12-05", 1, 0, 1, 0, 4, 6, 505, 6),
        ("2026-12-06", 1, 1, 1, 0, 4, 6, 490, 5),
        ("2026-12-07", 0, 1, 1, 1, 5, 6, 470, 5),
        ("2026-12-08", 1, 1, 1, 0, 5, 6, 480, 5),
        ("2026-12-09", 1, 1, 1, 1, 6, 6, 455, 4),
        ("2026-12-10", 1, 1, 0, 1, 5, 6, 465, 4),
        ("2026-12-11", 1, 1, 1, 1, 6, 6, 440, 4),
        ("2026-12-12", 1, 1, 1, 0, 6, 6, 450, 3),
        ("2026-12-13", 1, 1, 1, 1, 7, 6, 425, 3),
        ("2026-12-14", 1, 1, 1, 1, 6, 6, 430, 3),
        ("2026-12-15", 1, 1, 1, 1, 6, 6, 415, 2),
        ("2026-12-16", 1, 1, 1, 1, 7, 6, 410, 2),
        ("2026-12-17", 1, 1, 1, 1, 6, 6, 400, 2),
    ]
    return [
        {"date": d,
         "checks": {"neck": bool(n), "shoulders": bool(s),
                    "back": bool(b), "hips": bool(h)},
         "breaks_done": done, "breaks_goal": goal,
         "sitting_minutes": sitting, "discomfort": discomfort}
        for d, n, s, b, h, done, goal, sitting, discomfort in rows
    ]


def chart_svg(records):
    """Deterministic SVG: daily check adherence bars + discomfort line."""
    summary = analyze(records)
    rows = summary["records"]
    width, height = 880, 460
    x0, x1, y_top, y_base = 70, 830, 90, 390
    step = (x1 - x0) / max(1, len(rows))
    bar_w = min(34.0, step * 0.55)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        'role="img" aria-label="Posture care adherence and discomfort by day">',
        f'<rect width="{width}" height="{height}" fill="#14100a"/>',
        '<text x="40" y="46" font-family="monospace" font-size="24" '
        'font-weight="700" fill="#fff7e6">ARA 1130 — Care checks vs discomfort</text>',
        '<text x="40" y="72" font-family="monospace" font-size="14" '
        'fill="#fbbf24">amber bars: region checks done (0-4) · '
        'red line: discomfort (0-10)</text>',
    ]
    for grid in range(5):
        y = y_base - grid * (y_base - y_top) / 4
        out.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" '
                   'stroke="#3f3a30" stroke-width="1"/>')
        out.append(f'<text x="{x0 - 26}" y="{y + 5:.1f}" font-family="monospace" '
                   f'font-size="13" fill="#d6c9a8">{grid}</text>')
    points = []
    for i, r in enumerate(rows):
        cx = x0 + step * i + step / 2
        bar_h = r["checks_done"] / 4 * (y_base - y_top)
        out.append(f'<rect x="{cx - bar_w / 2:.1f}" y="{y_base - bar_h:.1f}" '
                   f'width="{bar_w:.1f}" height="{bar_h:.1f}" rx="6" fill="#f59e0b"/>')
        y = y_base - r["discomfort"] / 10 * (y_base - y_top)
        points.append(f"{cx:.1f},{y:.1f}")
        out.append(f'<text x="{cx - 17:.1f}" y="420" font-family="monospace" '
                   f'font-size="12" fill="#d6c9a8">{r["date"][5:]}</text>')
    out.append(f'<polyline points="{" ".join(points)}" fill="none" '
               'stroke="#f87171" stroke-width="4" stroke-linejoin="round"/>')
    for point in points:
        cx, cy = point.split(",")
        out.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#f87171" '
                   'stroke="#ffffff" stroke-width="2"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
