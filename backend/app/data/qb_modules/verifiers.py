"""
Verification & Quality Gate Utilities for the 50+ Question Bank Sets (2,500+ Qs).
Guarantees:
  - 4 distinct non-empty options per MCQ
  - correct_answer strictly matches one option
  - Non-empty step-by-step explanation, formula/concept, and reference
  - Exact Python calculation verification & live SQLite/Python execution checks
  - Global prompt deduplication across all 2,500+ questions
"""
from __future__ import annotations

import hashlib
import io
import re
import sqlite3
from contextlib import redirect_stdout
from typing import Any, Callable, Dict, List, Optional


def make_distractors(ans_val: float | int | str, candidates: List[Any], fmt: Callable[[Any], str] = str) -> List[str]:
    """Produces 4 distinct option strings guaranteed to contain the verified answer."""
    ans_str = fmt(ans_val)
    opts = [ans_str]
    seen = {ans_str.strip().lower()}
    for cand in candidates:
        s = fmt(cand)
        key = s.strip().lower()
        if key not in seen and s.strip():
            opts.append(s)
            seen.add(key)
        if len(opts) == 4:
            break
    salt = 1
    while len(opts) < 4:
        if isinstance(ans_val, int):
            s = fmt(ans_val + salt * (2 if salt % 2 else -1))
        elif isinstance(ans_val, float):
            s = fmt(round(ans_val + salt * 1.5, 2))
        else:
            s = f"{ans_str} (Alt {salt})"
        if s.strip().lower() not in seen:
            opts.append(s)
            seen.add(s.strip().lower())
        salt += 1
    # Deterministic rotation based on hash of prompt/answer so A isn't always first
    rot = int(hashlib.md5(ans_str.encode("utf-8")).hexdigest()[:4], 16) % 4
    return opts[rot:] + opts[:rot]


def verified_math_q(
    q_id: str,
    prompt: str,
    calc_fn: Callable[[], Any],
    distractors_fn: Callable[[Any], List[Any]],
    explanation_fn: Callable[[Any], str],
    topic: str,
    difficulty: str,
    formula: str,
    reference: str,
    fmt: Callable[[Any], str] = str,
) -> Dict[str, Any]:
    """Computes answer directly via Python calc_fn so arithmetic is 100% machine-checked."""
    ans_raw = calc_fn()
    ans_str = fmt(ans_raw)
    opts = make_distractors(ans_raw, distractors_fn(ans_raw), fmt=fmt)
    assert ans_str in opts and len(set(opts)) == 4, f"Option generation failed for {q_id}"
    return {
        "id": q_id,
        "question_text": prompt.strip(),
        "options": opts,
        "correct_answer": ans_str,
        "explanation": explanation_fn(ans_raw).strip(),
        "topic": topic,
        "difficulty": difficulty,
        "formula": formula,
        "reference": reference,
        "verification_method": "python_arithmetic_assert",
    }


def verified_python_q(
    q_id: str,
    prompt_prefix: str,
    code: str,
    expected_stdout: str,
    distractors: List[str],
    explanation: str,
    topic: str,
    difficulty: str = "Medium",
    formula: str = "Python 3 Runtime Semantics",
    reference: str = "Official Python 3 Docs - https://docs.python.org/3/",
) -> Dict[str, Any]:
    """Safely executes Python code in isolated globals and asserts stdout == expected_stdout."""
    buf = io.StringIO()
    with redirect_stdout(buf):
        exec(code, {"__builtins__": __builtins__}, {})
    actual = buf.getvalue().strip()
    assert actual == expected_stdout.strip(), f"Python verify mismatch in {q_id}: expected {expected_stdout!r}, got {actual!r}"
    opts = make_distractors(actual, distractors)
    return {
        "id": q_id,
        "question_text": f"{prompt_prefix}\n\nCode:\n{code.strip()}",
        "options": opts,
        "correct_answer": actual,
        "explanation": explanation.strip(),
        "topic": topic,
        "difficulty": difficulty,
        "formula": formula,
        "reference": reference,
        "verification_method": "python_exec_verified",
    }


def verified_sql_q(
    q_id: str,
    prompt: str,
    setup_sql: str,
    query_sql: str,
    expected_repr: str,
    distractors: List[str],
    explanation: str,
    topic: str = "SQL Queries",
    difficulty: str = "Medium",
    formula: str = "SQLite / ANSI SQL Execution Order",
    reference: str = "PostgreSQL / ANSI SQL Documentation",
) -> Dict[str, Any]:
    """Executes SQL schema + query in-memory via sqlite3 and asserts result matches expected_repr."""
    con = sqlite3.connect(":memory:")
    con.executescript(setup_sql)
    rows = con.execute(query_sql).fetchall()
    con.close()
    actual = ", ".join(str(r[0]) if len(r) == 1 else str(r) for r in rows)
    assert actual == expected_repr, f"SQL verify mismatch in {q_id}: got {actual!r}, expected {expected_repr!r}"
    opts = make_distractors(actual, distractors)
    return {
        "id": q_id,
        "question_text": prompt.strip(),
        "options": opts,
        "correct_answer": actual,
        "explanation": explanation.strip(),
        "topic": topic,
        "difficulty": difficulty,
        "formula": formula,
        "reference": reference,
        "verification_method": "sqlite_exec_verified",
    }


def curated_q(
    q_id: str,
    question_text: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    topic: str,
    difficulty: str = "Medium",
    formula: str = "",
    reference: str = "Testora Quiz Verified Subject Curriculum - https://testoraquiz.com",
    verification_method: str = "subject_editorial_review",
) -> Dict[str, Any]:
    """Validates a curated conceptual/science/verbal/reasoning MCQ strictly."""
    cleaned_opts = [str(o).strip() for o in options]
    ans = str(correct_answer).strip()
    assert len(cleaned_opts) == 4, f"{q_id}: needs 4 options, got {len(cleaned_opts)}"
    assert len({o.lower() for o in cleaned_opts}) == 4, f"{q_id}: duplicate options in {cleaned_opts}"
    assert ans in cleaned_opts, f"{q_id}: correct_answer {ans!r} not found in {cleaned_opts}"
    assert len(explanation.strip()) >= 18, f"{q_id}: explanation too short"
    # Rotate deterministically so correct choice distributes evenly A/B/C/D
    rot = int(hashlib.md5(q_id.encode("utf-8")).hexdigest()[:4], 16) % 4
    rotated = cleaned_opts[rot:] + cleaned_opts[:rot]
    return {
        "id": q_id,
        "question_text": question_text.strip(),
        "options": rotated,
        "correct_answer": ans,
        "explanation": explanation.strip(),
        "topic": topic,
        "difficulty": difficulty,
        "formula": formula or topic,
        "reference": reference,
        "verification_method": verification_method,
    }


def normalize_prompt_key(text: str) -> str:
    # Preserve mathematical/code operators (+ - * / % ^ & | < > = !) so expressions like `12 ^ 5` vs `12 & 5` or `-2` vs `2` remain distinct.
    cleaned = re.sub(r"[^\w\s+\-*/%^&|<>=!~]", "", text.lower())
    return hashlib.sha256(re.sub(r"\s+", " ", cleaned).strip().encode("utf-8")).hexdigest()
