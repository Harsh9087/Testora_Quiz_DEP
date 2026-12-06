"""
Aggregated 50 Complete Question Bank Sets (2,500+ Verified Questions):
  - Quantitative Aptitude: 5 Sets (250 Qs)
  - Logical Reasoning: 4 Sets (200 Qs)
  - Verbal Ability & English: 3 Sets (150 Qs)
  - Programming & Coding: 5 Sets (250 Qs)
  - Computer Science & IT: 5 Sets (250 Qs)
  - Company-wise Placement: 8 Sets (400 Qs)
  - CAT & MBA Entrance: 3 Sets (150 Qs)
  - GATE: 3 Sets (150 Qs)
  - JEE Main & Advanced: 3 Sets (150 Qs)
  - NEET UG: 3 Sets (150 Qs)
  - UGC NET & SET: 2 Sets (100 Qs)
  - Banking & SSC: 2 Sets (100 Qs)
  - UPSC & MPSC: 2 Sets (100 Qs)
  - Interview Preparation: 2 Sets (100 Qs)
  Total: 50 Sets, 2,500 Verified Questions.
"""
from __future__ import annotations

from typing import Any, Dict, List

from app.data.qb_modules.qb_quant_lr_math import get_quant_lr_math_sets
from app.data.qb_modules.qb_prog_cs_tech import get_prog_cs_tech_sets
from app.data.qb_modules.qb_verbal_net_upsc_ssc_interview import get_verbal_net_upsc_ssc_interview_sets
from app.data.qb_modules.qb_jee_neet_company import get_jee_neet_company_sets


def get_all_question_bank_sets() -> List[Dict[str, Any]]:
    all_sets = (
        get_quant_lr_math_sets()
        + get_prog_cs_tech_sets()
        + get_verbal_net_upsc_ssc_interview_sets()
        + get_jee_neet_company_sets()
    )
    all_sets.sort(key=lambda s: int(s.get("display_order", 999)))
    return all_sets
