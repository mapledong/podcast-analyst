#!/usr/bin/env python3
"""Helpers for 2026-10-27 window summaries."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from src.template_config import template_path_for_podcast  # noqa: E402
from src.validate import load_template_config, validate_summary  # noqa: E402


def dump(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote", path.relative_to(ROOT), "concl", len(str(data.get("conclusion", "")).split()))


def en_std(eid, podcast, host, meta, rating, keywords, conclusion, background, facts, mental, insights, invest, quotes, chrono, notes, source):
    n = len(conclusion.split())
    assert 40 <= n <= 100, (eid, n)
    assert 3 <= len(keywords) <= 4
    assert 5 <= len(chrono["events"]) <= 10
    assert len(facts) == 3
    assert len(insights) == 3
    assert 1 <= len(invest) <= 3
    assert len(quotes) == 3
    return {
        "episode_id": eid,
        "podcast": podcast,
        "host": host,
        "metadata": meta,
        "episode_rating": {"overall": rating},
        "keywords": keywords,
        "conclusion": conclusion,
        "background": background,
        "important_facts": facts,
        "mental_model": mental,
        "key_insights": insights,
        "top_investment_implications": invest,
        "golden_quotes": quotes,
        "chronology": chrono,
        "review_notes": notes,
        "extraction_meta": {
            "model": "manual-gpt-agent-v4.10",
            "transcript_source": source,
            "status": "approved",
            "template_version": "4.10",
        },
    }


def validate_file(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    tmpl = load_template_config(template_path_for_podcast(data.get("podcast")))
    report = validate_summary(data, tmpl)
    print(
        f"validate {path.name}: passed={report.passed} words={report.total_words} "
        f"min={report.min_total_words} max={report.max_total_words}"
    )
    for issue in report.issues:
        print(f"  {issue.severity}: {issue.section}: {issue.message}")
    if not report.passed:
        raise SystemExit(f"validation failed: {path}")
