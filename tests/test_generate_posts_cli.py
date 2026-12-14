import sys
from pathlib import Path
from typing import List, Dict

import pytest

# Ensure project root and scripts directory are importable
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SCRIPTS_DIR = ROOT / "scripts"
if SCRIPTS_DIR.is_dir() and str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import scripts.generate_posts as gp


def _run_main(monkeypatch, argv: List[str], daily_map: Dict[str, Dict]):
    """Run generate_posts.main with network/AI calls mocked out."""
    calls = []

    def fake_update_cache(target_dates):
        return daily_map

    def fake_process_date(date_str, link, slug, posts_dir, **kwargs):
        calls.append(
            {
                "date": date_str,
                "link": link,
                "slug": slug,
                "posts_dir": posts_dir,
                **kwargs,
            }
        )
        return True

    monkeypatch.setattr(gp, "update_cache_if_needed", fake_update_cache)
    monkeypatch.setattr(gp, "process_date", fake_process_date)
    monkeypatch.setattr(gp.time, "sleep", lambda s: None)
    monkeypatch.setattr(sys, "argv", ["generate_posts.py"] + argv)

    code = gp.main()
    return code, calls


def test_single_date_all_default_models(monkeypatch):
    daily = {"2025-11-01": {"link": "/problems/foo/", "titleSlug": "foo"}}
    code, calls = _run_main(monkeypatch, ["2025-11-01"], daily)

    assert code == 0
    assert len(calls) == 1
    assert calls[0]["date"] == "2025-11-01"
    assert calls[0]["posts_dir"] == gp.DAILY_POSTS_DIR


def test_date_range_all_default_models(monkeypatch):
    daily = {
        "2025-11-01": {"link": "/problems/foo/", "titleSlug": "foo"},
        "2025-11-02": {"link": "/problems/bar/", "titleSlug": "bar"},
    }
    code, calls = _run_main(monkeypatch, ["2025-11-01", "2025-11-02"], daily)

    assert code == 0
    assert len(calls) == 2
    assert [c["date"] for c in calls] == ["2025-11-01", "2025-11-02"]


def test_invalid_date_arguments_return_error(monkeypatch):
    daily = {"2025-11-01": {"link": "/problems/foo/", "titleSlug": "foo"}}
    code_bad_start, calls1 = _run_main(monkeypatch, ["2025-13-99"], daily)
    assert code_bad_start == 1
    assert calls1 == []

    code_bad_end, calls2 = _run_main(monkeypatch, ["2025-11-01", "2025-11-5"], daily)
    assert code_bad_end == 1
    assert calls2 == []


def test_cli_passes_provider_model_and_only_missing(monkeypatch):
    daily = {"2025-11-01": {"link": "/problems/foo/", "titleSlug": "foo"}}
    code, calls = _run_main(
        monkeypatch,
        ["--provider", "agy", "--model", "claude-sonnet-5-5-low", "--only-missing", "2025-11-01"],
        daily,
    )
    assert code == 0
    assert len(calls) == 1
    assert calls[0]["provider"] == "agy"
    assert calls[0]["model_name"] == "claude-sonnet-5-5-low"
    assert calls[0]["only_missing"] is True


def test_cli_explicit_gemini_overrides_ai_provider_env(monkeypatch):
    monkeypatch.setenv("AI_PROVIDER", "agy")
    daily = {"2025-11-01": {"link": "/problems/foo/", "titleSlug": "foo"}}
    code, calls = _run_main(monkeypatch, ["--provider", "gemini", "2025-11-01"], daily)
    assert code == 0
    assert len(calls) == 1
    assert calls[0]["provider"] == "gemini"


def test_generated_at_is_utc_without_trailing_space(monkeypatch):
    class FakeGen:
        model_name = "gemini-3.8-flash"

        def __init__(self, provider=None, model_name=None):
            pass

        def generate_solution(self, problem_data):
            return {
                "approach": "Simple approach",
                "time_complexity": "O(1)",
                "space_complexity": "O(1)",
                "solutions": {"python": "return 1"},
                "elapsed_time": 0.5,
            }

    monkeypatch.setattr(gp, "AISolutionGenerator", FakeGen)
    FakeGen.is_valid_code = staticmethod(lambda c: isinstance(c, str) and bool(c.strip()))
    sols = gp.generate_ai_solutions({"title": "Demo"})
    assert len(sols) == 1
    assert sols[0]["generated_at"].endswith(" UTC")
    assert not sols[0]["generated_at"].endswith(" ")
