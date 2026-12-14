# Finance & Accounting Exam Commute Drills

Zero-dependency commute pacing CLI, Airplane Mode offline verification checklist, and structured official MCQ pace reference across **CIA, CPA, CFA, CMA, CAIA, EA, FRM, and CFP**.

Built for working professionals turning 15-to-30-minute daily mobile blocks into measurable exam-day readiness.

- **Phone Study Playbook:** [How to Study for Finance Exams on Your Phone](https://gavelprep.com/study-exam-on-your-phone)
- **Offline App Guide:** [Offline Finance & Accounting Exam Prep Apps](https://gavelprep.com/offline-exam-prep-apps)
- **Live Mobile App:** [CIA Exam Prep 2027 (iOS & Android)](https://gavelprep.com/cia-app)

---

## Official MCQ Pace & 15-Minute Phone Targets

| Exam | MCQ Score Share | Official MCQ Pace | 15-Min Phone Sprint Target | Mobile Hub |
| --- | --- | --- | --- | --- |
| **CIA** | 100% (3 parts) | 1.2 min/Q | 10 to 12 Qs | [gavelprep.com/cia-app](https://gavelprep.com/cia-app) |
| **CAIA** | 100% L1 / 70% L2 | 1.2 min/Q | 10 to 12 Qs | [gavelprep.com/caia-app](https://gavelprep.com/caia-app) |
| **CFA** | 100% L1-L2 / 50% L3 | 1.5 min/Q (L1) | 8 to 10 Qs | [gavelprep.com/cfa-app](https://gavelprep.com/cfa-app) |
| **CMA** | 75% (50% gate) | 1.8 min/Q | 7 to 8 Qs | [gavelprep.com/cma-app](https://gavelprep.com/cma-app) |
| **CPA** | 50% (60% ISC) | 1.5-2.0 min/Q | 7 to 10 Qs | [gavelprep.com/cpa-app](https://gavelprep.com/cpa-app) |
| **EA** | 100% (3 parts) | 2.1 min/Q | 6 to 7 Qs | [gavelprep.com/ea-app](https://gavelprep.com/ea-app) |
| **CFP** | 100% (170 Qs) | 2.1 min/Q | 6 to 7 Qs | [gavelprep.com/cfp-app](https://gavelprep.com/cfp-app) |
| **FRM** | 100% (2 parts) | 2.4-3.0 min/Q | 5 to 6 Qs | [gavelprep.com/frm-app](https://gavelprep.com/frm-app) |

---

## Run the Commute Pacing Calculator

```bash
python3 scripts/commute_pacing_planner.py --exam cia --minutes 30 --days-per-week 6 --bank-size 2207
```

Calculates exact daily question volume (reserving 25% of every commute block for reading wrong-answer explanations), weekly throughput, and total weeks to complete your target question bank.

---

## Included Files

- `scripts/commute_pacing_planner.py` - Zero-dependency Python 3 pacing calculator across all 8 exams
- `checklists/airplane-mode-offline-test.md` - 5-step cold-launch Airplane Mode test for verifying offline exam prep apps before flights or underground rail commutes

---

## License & Disclosure

MIT License. Published by [Gavel Prep](https://gavelprep.com) as an independent mobile study utility. Not affiliated with or endorsed by any exam-granting body.
