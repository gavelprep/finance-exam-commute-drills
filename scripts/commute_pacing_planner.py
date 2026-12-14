#!/usr/bin/env python3
"""Commute pacing calculator for mobile accounting & finance exam prep.

Estimates daily question volume (reserving 25% of each commute block for
reading right-and-wrong explanations), weekly throughput, and weeks needed
to complete a target question bank.
"""

import argparse
import math

EXAMS = {
    "cia": {"name": "CIA", "min_per_q": 1.2, "mcq_share": "100%", "hub": "https://gavelprep.com/cia-app"},
    "caia": {"name": "CAIA", "min_per_q": 1.2, "mcq_share": "100% L1 / 70% L2", "hub": "https://gavelprep.com/caia-app"},
    "cfa": {"name": "CFA", "min_per_q": 1.5, "mcq_share": "100% L1-L2 / 50% L3", "hub": "https://gavelprep.com/cfa-app"},
    "cma": {"name": "CMA", "min_per_q": 1.8, "mcq_share": "75% (50% gate)", "hub": "https://gavelprep.com/cma-app"},
    "cpa": {"name": "CPA", "min_per_q": 1.75, "mcq_share": "50% (60% ISC)", "hub": "https://gavelprep.com/cpa-app"},
    "ea": {"name": "EA", "min_per_q": 2.1, "mcq_share": "100%", "hub": "https://gavelprep.com/ea-app"},
    "cfp": {"name": "CFP", "min_per_q": 2.1, "mcq_share": "100%", "hub": "https://gavelprep.com/cfp-app"},
    "frm": {"name": "FRM", "min_per_q": 2.7, "mcq_share": "100%", "hub": "https://gavelprep.com/frm-app"},
}


def plan(exam_key: str, minutes_per_day: int, days_per_week: int, bank_size: int, review_reserve: float = 0.25) -> dict:
    spec = EXAMS[exam_key]
    active_minutes = minutes_per_day * (1.0 - review_reserve)
    qs_per_day = max(1, int(active_minutes // spec["min_per_q"]))
    qs_per_week = qs_per_day * days_per_week
    weeks = math.ceil(bank_size / qs_per_week)
    return {
        "exam": spec["name"],
        "mcq_share": spec["mcq_share"],
        "official_min_per_q": spec["min_per_q"],
        "daily_questions": qs_per_day,
        "weekly_questions": qs_per_week,
        "review_minutes_per_day": round(minutes_per_day * review_reserve, 1),
        "weeks_to_clear_bank": weeks,
        "hub": spec["hub"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Mobile exam commute pacing calculator")
    parser.add_argument("--exam", choices=sorted(EXAMS.keys()), required=True)
    parser.add_argument("--minutes", type=int, default=30, help="Total daily mobile study minutes")
    parser.add_argument("--days-per-week", type=int, default=6, help="Active study days per week")
    parser.add_argument("--bank-size", type=int, default=2000, help="Total practice questions in target bank")
    args = parser.parse_args()

    res = plan(args.exam, args.minutes, args.days_per_week, args.bank_size)
    print(f"Exam: {res['exam']} ({res['mcq_share']} MCQ, {res['official_min_per_q']} min/Q)")
    print(f"Daily target: {res['daily_questions']} questions + {res['review_minutes_per_day']} min rationale review")
    print(f"Weekly throughput: {res['weekly_questions']} questions/week")
    print(f"Estimated weeks to clear {args.bank_size} questions: {res['weeks_to_clear_bank']} weeks")
    print(f"Mobile guide: {res['hub']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
